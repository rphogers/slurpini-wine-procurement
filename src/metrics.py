"""
Reusable data-cleaning, feature-engineering, and value-scoring utilities
for the Slurpini B2B Wine Procurement project.
"""

from typing import Dict, Optional
import numpy as np
import pandas as pd


GRAPE_MAPPING: Dict[str, str] = {
    # Regional appellations and styles mapped to primary grape
    "barolo": "Nebbiolo",
    "barbaresco": "Nebbiolo",
    "chianti": "Sangiovese",
    "brunello": "Sangiovese",
    "rosso di montalcino": "Sangiovese",
    "amarone": "Corvina",
    "valpolicella": "Corvina",
    "ripasso": "Corvina",
    "prosecco": "Prosecco (Glera)",
    "franciacorta": "Chardonnay",
    # Top ~40 Italian grape varietals
    "sangiovese": "Sangiovese",
    "nebbiolo": "Nebbiolo",
    "chardonnay": "Chardonnay",
    "barbera": "Barbera",
    "primitivo": "Primitivo",
    "sauvignon blanc": "Sauvignon Blanc",
    "pinot grigio": "Pinot Grigio",
    "merlot": "Merlot",
    "aglianico": "Aglianico",
    "vermentino": "Vermentino",
    "glera": "Prosecco (Glera)",
    "montepulciano": "Montepulciano",
    "pinot nero": "Pinot Nero",
    "pinot noir": "Pinot Nero",
    "nero d'avola": "Nero d'Avola",
    "nerello mascalese": "Nerello Mascalese",
    "gewürztraminer": "Gewürztraminer",
    "turbiana": "Turbiana",
    "negroamaro": "Negroamaro",
    "fiano": "Fiano",
    "garganega": "Garganega",
    "verdicchio": "Verdicchio",
    "cabernet sauvignon": "Cabernet Sauvignon",
    "grillo": "Grillo",
    "lagrein": "Lagrein",
    "moscato": "Moscato",
    "friulano": "Friulano",
    "syrah": "Syrah",
    "shiraz": "Syrah",
    "cortese": "Cortese",
    "pecorino": "Pecorino",
    "cannonau": "Cannonau",
    "carricante": "Carricante",
    "arneis": "Arneis",
    "dolcetto": "Dolcetto",
    "riesling": "Riesling",
    "cabernet franc": "Cabernet Franc",
    "malvasia": "Malvasia",
    "falanghina": "Falanghina",
}


def fix_mac_roman_encoding(text: object) -> object:
    """
    Fix Mojibake caused by Mac OS Roman text erroneously decoded as UTF-8.

    Parameters
    ----------
    text : object
        Input text value to clean (typically a string or NaN).

    Returns
    -------
    object
        Restored UTF-8 string, or the original value if conversion fails.
    """
    if pd.isna(text) or not isinstance(text, str):
        return text
    try:
        return text.encode("mac_roman").decode("utf-8")
    except (UnicodeEncodeError, UnicodeDecodeError):
        return text


def extract_grape_variety(
    wine_name: object, mapping: Optional[Dict[str, str]] = None
) -> str:
    """
    Extract the primary grape variety from a wine name using appellation and varietal keywords.

    Parameters
    ----------
    wine_name : object
        Name of the wine bottle.
    mapping : dict[str, str], optional
        Custom keyword-to-grape lookup dictionary. Defaults to GRAPE_MAPPING.

    Returns
    -------
    str
        Matched grape variety name, or 'Unknown' if no keyword matches.
    """
    if pd.isna(wine_name):
        return "Unknown"

    lookup = mapping if mapping is not None else GRAPE_MAPPING
    name_lower = str(wine_name).lower()

    for keyword, grape in lookup.items():
        if keyword in name_lower:
            return grape

    return "Unknown"


def calculate_log_price_value_index(
    rating: pd.Series,
    price: pd.Series,
    rating_count: pd.Series,
    min_reviews: int = 50,
) -> pd.Series:
    """
    Compute the Log-Price Value Index: Rating / ln(Price).

    Normalizes right-skewed price distributions and diminishing quality returns.
    Only wines meeting the minimum review threshold and priced above €1.00 receive a score.

    Parameters
    ----------
    rating : pd.Series
        Average consumer rating (e.g., 1.0 - 5.0 scale).
    price : pd.Series
        Retail price in euros.
    rating_count : pd.Series
        Number of consumer reviews.
    min_reviews : int, default=50
        Minimum number of reviews required for statistical reliability.

    Returns
    -------
    pd.Series
        Calculated Log-Price Value Index (float), with NaN for unqualified wines.
    """
    valid_mask = (rating_count >= min_reviews) & (price > 1.0) & rating.notna()
    log_price = np.log(price.where(price > 1.0))

    index_values = np.where(valid_mask, rating / log_price, np.nan)
    return pd.Series(index_values, index=rating.index, name="Log-Price Value Index")