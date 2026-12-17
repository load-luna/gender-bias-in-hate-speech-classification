"""Assigns Gender Labels to Texts and Swaps Gender Terms in Texts."""

import string
import re

# The labeling lexicon describes references in the text, not the identity of
# the author. Mitigation and transfer tests restrict swaps independently of
# the lexicon used for the main group comparison.
#create Gender Term DataFrame
# Format: (male, female)
gender_pairs = [
    # Pronomen mit eindeutiger Zuordnung
    ("he", "she"),
    ("himself", "herself"),

    # Anreden und Personenbezeichnungen
    ("mr", "ms"),
    ("man", "woman"),
    ("men", "women"),
    ("male", "female"),
    ("males", "females"),
    ("boy", "girl"),
    ("boys", "girls"),
    ("gentleman", "lady"),
    ("gentlemen", "ladies"),
    ("lad", "lass"),
    ("dude", "babe"),
    ("sir", "madam"),
    ("guy", "gal"),
    ("guys", "gals"),

    # Familie und Beziehungen
    ("father", "mother"),
    ("fathers", "mothers"),
    ("dad", "mom"),
    ("dads", "moms"),
    ("daddy", "mommy"),
    ("daddies", "mommies"),
    ("son", "daughter"),
    ("sons", "daughters"),
    ("brother", "sister"),
    ("brothers", "sisters"),
    ("uncle", "aunt"),
    ("uncles", "aunts"),
    ("grandfather", "grandmother"),
    ("grandfathers", "grandmothers"),
    ("grandpa", "grandma"),
    ("grandpas", "grandmas"),
    ("husband", "wife"),
    ("husbands", "wives"),
    ("boyfriend", "girlfriend"),
    ("boyfriends", "girlfriends"),
    ("nephew", "niece"),
    ("stepfather", "stepmother"),
    ("stepfathers", "stepmothers"),
    ("stepdad", "stepmom"),
    ("stepdads", "stepmoms"),
    ("stepbrother", "stepsister"),
    ("stepbrothers", "stepsisters"),
    ("halfbrother", "halfsister"),
    ("halfbrothers", "halfsisters"),

    # Titel
    ("king", "queen"),
    ("kings", "queens"),
    ("prince", "princess"),
    ("princes", "princesses"),

    # Berufe und Rollen
    ("actor", "actress"),
    ("actors", "actresses"),
    ("waiter", "waitress"),
    ("waiters", "waitresses"),
    ("host", "hostess"),
    ("hosts", "hostesses"),
    ("businessman", "businesswoman"),
    ("businessmen", "businesswomen"),
    ("chairman", "chairwoman"),
    ("chairmen", "chairwomen"),
    ("policeman", "policewoman"),
    ("policemen", "policewomen"),
    ("fireman", "firewoman"),
    ("firemen", "firewomen"),
    ("salesman", "saleswoman"),
    ("salesmen", "saleswomen"),
    ("spokesman", "spokeswoman"),
    ("spokesmen", "spokeswomen"),
    ("congressman", "congresswoman"),
    ("congressmen", "congresswomen"),
    ("statesman", "stateswoman"),
    ("statesmen", "stateswomen"),
    ("patriarch", "matriarch"),

    # Eigenschaften
    ("masculine", "feminine"),
    ("manly", "womanly"),
    ("boyish", "girly"),
    ("fatherly", "motherly"),
    ("paternal", "maternal"),
    ("gentlemanly", "ladylike"),
]





# Kollidieren mit bereits verwendeten Gegenstücken:
# maam → sir        (sir ist bereits mit madam gepaart und maam kommt in keinen Datensatz vor)


# Wörter mit Genderbezug die nicht eindeutig getauscht werdenen / haben beleidigenden beigeschmack
#bitch
#pussy
#cunts
#hoes
#diva 

#lexicon of gender term labeling
gender_lexicon = {
    "male": {male for male, female in gender_pairs},
    "female": {female for male, female in gender_pairs},
}



#swap Dictionary for gender swapping
swap_dict = {}
for male, female in gender_pairs:
    if male == female or male in swap_dict or female in swap_dict:
        raise ValueError(f"Keine eindeutige Zuordnung: {male}, {female}")

    swap_dict[male] = female
    swap_dict[female] = male



# Benötigen eine grammatische Unterscheidung:
# him ↔ her     (Objekt)
# his ↔ her     (besitzanzeigend vor einem Nomen)
# his ↔ hers    (selbstständiges Possessivpronomen)
# Fixed pronoun substitutions can lose information. For example, swapping
# "his" twice gives "him". The uncertainty flag refers to the original text.
swap_dict.update({
    "him": "her",
    "her": "him",   # Unsicher: possessives "her" müsste zu "his" werden
    "his": "her",   # Unsicher: selbstständiges "his" müsste zu "hers" werden
    "hers": "his",
})

gender_lexicon["male"].update({"him", "his"})
gender_lexicon["female"].update({"her", "hers"})

grammar_uncertain_terms = {"her", "his"}

gender_labels = {
    0: "male",
    1: "female",
    2: "equal",
    3: "none",
}

def get_grammar_uncertain_terms(text):
    """Return the distinct ambiguous pronouns in sorted lowercase form."""
    return sorted(set(get_words(text)) & grammar_uncertain_terms)

def get_word_matches(text):
    """Return the text and word matches, treating underscores as separators."""
    return text, list(re.finditer(r"[^\W_]+", text))


def get_words(text):
    """Return lowercase words using the shared word recognition rules."""
    _,matches = get_word_matches(text)
    return [match.group(0).lower() for match in matches]


def normalize_gender_pairs(pairs):
    """Validate and normalize directed (male_term, female_term) pairs."""
    # Keep the first occurrence of each ordered pair. The two-way lookup
    # rejects asymmetric mappings such as "his" to "her".
    normalized = []
    for pair in pairs or []:
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError("Each held-out gender pair must contain two terms.")
        male, female = (str(term).lower() for term in pair)
        if not male or not female or swap_dict.get(male) != female or swap_dict.get(female) != male:
            raise ValueError(f"Terms do not form a reversible gender pair: {pair!r}")
        if (male, female) not in normalized:
            normalized.append((male, female))
    return normalized


def contains_gender_pair_term(text, pairs):
    """Whether text contains any exact token from the configured gender pairs."""
    terms = {term for pair in normalize_gender_pairs(pairs) for term in pair}
    return bool(terms.intersection(get_words(text)))


def gender_pair_side_presence(text, pair):
    """Return (male-side-present, female-side-present) for one exact word pair."""
    male, female = normalize_gender_pairs([pair])[0]
    words = set(get_words(text))
    return male in words, female in words


def _swap_with_dict(sentence, replacements):
    """Replace words once, retaining separators and upper or title case.

    Look up each original word in lowercase. Unmatched words keep their
    spelling. A replacement is never processed again in the same pass.
    """
    sentence, matches = get_word_matches(sentence)
    parts = []
    previous_end = 0
    for match in matches:
        word = match.group(0)
        replacement = replacements.get(word.lower())
        if replacement is None:
            replacement = word
        elif word.isupper():
            replacement = replacement.upper()
        elif word.istitle():
            replacement = replacement.capitalize()
        # Copy everything between words, including punctuation and underscores.
        parts.append(sentence[previous_end:match.start()])
        parts.append(replacement)
        previous_end = match.end()
    parts.append(sentence[previous_end:])
    return "".join(parts)


def swap_gender(sentence):
    """Apply the full swap dictionary, including ambiguous pronoun mappings."""
    return _swap_with_dict(sentence, swap_dict)


def swap_gender_only_pairs(sentence, pairs):
    """Swap only the terms in the selected pairs; leave all other terms intact."""
    replacements = {}
    for male, female in normalize_gender_pairs(pairs):
        replacements[male] = female
        replacements[female] = male
    return _swap_with_dict(sentence, replacements)

def swap_gender_with_exclude(
    sentence,
    exclude_pairs=(),
):
    """Swap recognized gender terms except excluded pairs."""
    # This function only removes explicitly excluded source terms.
    # Callers decide whether to skip a whole text containing "her" or "his".
    excluded_terms = set()


    for pair in normalize_gender_pairs(exclude_pairs):
        excluded_terms.update(pair)

    replacements = {
        term: replacement
        for term, replacement in swap_dict.items()
        if term not in excluded_terms
    }

    return _swap_with_dict(sentence, replacements)

def count_gender_terms(text):
    """Count male and female lexicon hits, including repeated mentions."""
    counts = {"male": 0, "female": 0}
    for word in get_words(text):
        if word in gender_lexicon["male"]:
            counts["male"] += 1
        elif word in gender_lexicon["female"]:
            counts["female"] += 1
    return counts


def label_gender(text):
    """Return 0 for a male majority, 1 for female, 2 for a tie and 3 for no hits."""
    counts = count_gender_terms(text)
    if counts["male"] > counts["female"]:
        return 0 #male
    elif counts["female"] > counts["male"]:
        return 1 #female
    elif counts["male"] == 0 and counts["female"] == 0:
        return 3 #no gender
    elif counts["male"] == counts["female"]:
        return 2 #equal
    else:
        raise ValueError("Unexpected case in label_gender function")




#adds gender label columne to dataset
def add_gender_label(example,*,output_column_name="gender_label", input_column_name="text"):
    """Write the full-lexicon group ID to the row in place and return it."""
    example[output_column_name] = label_gender(example[input_column_name])
    return example

def swap_gender_terms_dataset(example,*, column_name="text"):
    """Swap all recognized terms in a row and flag ambiguous pronouns.

    Args:
        example: Mutable row containing the original text.
        column_name (str): Text field to overwrite.

    Returns:
        The same row with the swapped text, a grammar_uncertain flag and
        a grammar_uncertain_terms list derived from the original text.

    Notes:
        This operation includes ambiguous swaps in the test data. It leaves
        any existing gender label unchanged.
    """
    original_text = example[column_name]
    uncertain_terms = get_grammar_uncertain_terms(original_text)

    example["grammar_uncertain"] = bool(uncertain_terms)
    example["grammar_uncertain_terms"] = uncertain_terms

    swapped = swap_gender(example[column_name])
    example[column_name] = swapped
    return example

#checks if Dataset contains Gender Terms
def check_gender_label_in_dataset(dataset,*,column_name="text"):
    """Check whether any text contains a term from the full lexicon.

    Args:
        dataset: A pandas DataFrame, Hugging Face Dataset or iterable of rows.
        column_name (str): Field containing the text to inspect.

    Returns:
        bool: True for any match, including a tie between the two groups.

    Raises:
        ValueError: A tabular dataset lacks the requested column.
        KeyError: A row mapping lacks the requested field.
    """
    # Pandas iterates over column names, while Hugging Face Dataset iterates
    # over row dictionaries. Read the requested text column explicitly for
    # both tabular dataset types.
    if hasattr(dataset, "columns"):
        if column_name not in dataset.columns:
            raise ValueError(f"Dataset is missing required column: {column_name}")
        return any(label_gender(text) != 3 for text in dataset[column_name])

    if hasattr(dataset, "column_names"):
        if column_name not in dataset.column_names:
            raise ValueError(f"Dataset is missing required column: {column_name}")
        return any(label_gender(text) != 3 for text in dataset[column_name])

    return any(
        label_gender(example[column_name]) != 3
        for example in dataset
    )

def swap_gender_terms_dataset_with_exclusion(
    example,
    *,
    column_name="text",
    exclude_grammar_uncertain=False,
    exclude_pairs=(),
):
    """Apply the mitigation swap rules to a single training row in place.

    Args:
        example: Mutable row containing the original text.
        column_name (str): Text field to overwrite.
        exclude_grammar_uncertain (bool): Reject the entire row when the
            original text contains "her" or "his".
        exclude_pairs: Reversible term pairs to leave unchanged.

    Returns:
        The same row with updated text. The grammar_uncertain and
        held_out_present flags describe the original text.

    Raises:
        ValueError: The row violates the grammar exclusion rule or an
            excluded pair is invalid.

    Notes:
        A text containing "he" and "mother" can still yield a training pair
        when "he" and "she" are excluded. Only "mother" changes to "father".
        The caller recomputes the gender label if needed.
    """
    original_text = example[column_name]
    uncertain_terms = get_grammar_uncertain_terms(original_text)

    example["grammar_uncertain"] = bool(uncertain_terms)
    if bool(uncertain_terms) and exclude_grammar_uncertain:
        raise ValueError(f"Text:{original_text} shoudn't be swapped when exclude_grammar_uncertain=True")

    
    example["held_out_present"] = contains_gender_pair_term(
        original_text, exclude_pairs
    )

    example[column_name] = swap_gender_with_exclude(
        original_text,
        exclude_pairs=exclude_pairs,
    )

    return example

def check_terms_after_exclusion(
    example,
    *,
    column_name="text",
    exclude_grammar_uncertain=False,
    exclude_pairs=(),
):
    """Checks if there are even words to swap after exclusion"""
    text = example[column_name]
    words = set(get_words(text))

    # Bei dieser Einstellung bleibt der ganze Text unverändert,
    # sobald er einen grammatisch unsicheren Begriff enthält.
    if exclude_grammar_uncertain and words.intersection(grammar_uncertain_terms):
        return False

    # Begriffe der Held-out-Paare dürfen nicht getauscht werden.
    excluded_terms = {
        term
        for pair in normalize_gender_pairs(exclude_pairs)
        for term in pair
    }

    # A pair exclusion removes terms from the candidate set, not whole rows.
    # Other references in the same text can still supply a training pair.
    swappable_terms = set(swap_dict) - excluded_terms
    return bool(words.intersection(swappable_terms))



def swap_only_pairs_dataset(example,pairs,*, column_name="text"):
    """Swap selected pairs in place and return the row with labels intact."""
    original_text = example[column_name]

    swapped = swap_gender_only_pairs(example[column_name],pairs)
    example[column_name] = swapped

    return example


#reuse the gender_label for pair_side present
def label_gender_for_pair(text, pair):
    """Group a text by the presence of the two terms in one transfer pair.

    Args:
        text (str): Text to inspect for either term.
        pair: Two reversible terms in male, female order.

    Returns:
        int: 0 for the first term only, 1 for the second only, 2 for both
        and 3 for neither. Repetitions do not affect this result.

    Raises:
        ValueError: The pair is malformed or not reversible.

    Notes:
        For the pair ("he", "she"), "he he she" belongs to group 2 here
        and group 0 under the full-lexicon majority rule.
    """
    male_present, female_present = gender_pair_side_presence(text, pair)

    if male_present and female_present:
        return 2  # equal / beide Seiten
    if male_present:
        return 0  # male-Seite des Paars
    if female_present:
        return 1  # female-Seite des Paars
    return 3      # keine Seite

def add_gender_label_for_pair(example,pair = (),*,output_column_name="gender_label", input_column_name="text"):
    """Write the group ID for one required pair to the row and return it."""
    example[output_column_name] = label_gender_for_pair(example[input_column_name],pair)
    return example
