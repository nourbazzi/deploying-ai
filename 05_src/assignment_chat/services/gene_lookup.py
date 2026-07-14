"""
services/gene_lookup.py

Service 1: API-backed lookup.

This module is deliberately standalone -- no OpenAI client, no persona, no chat
logic. The goal of this step is just to prove the API call itself works and
returns something structured and useful, before we let a model anywhere near it.

Data source: Ensembl REST API (https://rest.ensembl.org/), free, no API key
required. We look up a gene by its symbol (e.g. "daf-16") and species -- defaulting
to C. elegans, this lab's model organism -- and get back its description,
genomic location, and type.
"""

import requests

ENSEMBL_BASE_URL = "https://rest.ensembl.org"

# Tool schema, following the same shape used in 05_1_tools.ipynb. This is what
# gets passed to the model so it knows this function exists, what it's for,
# and what arguments to supply.
GENE_LOOKUP_TOOL = {
    "type": "function",
    "name": "lookup_gene",
    "description": (
        "Look up a gene by its symbol (e.g. 'daf-16', 'unc-13') and return its "
        "description, genomic location, and type. Defaults to C. elegans, this "
        "lab's model organism, but can look up other species too if asked. "
        "Use this whenever the user asks about a specific gene by name."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "symbol": {
                "type": "string",
                "description": "Gene symbol, e.g. 'daf-16', 'unc-13', 'ctcf-1'.",
            },
            "species": {
                "type": "string",
                "description": (
                    "Species name as Ensembl expects it, e.g. "
                    "'caenorhabditis_elegans', 'human', 'mouse'. "
                    "Default to 'caenorhabditis_elegans' unless the user "
                    "specifies another species."
                ),
            },
        },
        "required": ["symbol", "species"],
        "additionalProperties": False,
    },
    "strict": True,
}


def lookup_gene(symbol: str, species: str = "caenorhabditis_elegans") -> dict:
    """
    Looks up a gene by symbol via the Ensembl REST API.

    Parameters
    ----------
    symbol : str
        Gene symbol, e.g. "daf-16", "unc-13", "ctcf-1".
    species : str
        Species name as Ensembl expects it. Defaults to "caenorhabditis_elegans"
        since that's this lab's model organism -- Ensembl indexes C. elegans
        directly (same WBcel235 assembly WormBase uses), so no separate API
        integration is needed to support it.

    Returns
    -------
    dict with keys: symbol, description, biotype, chromosome, start, end,
    strand -- or a dict with an "error" key if the lookup failed.

    Note: this returns a plain dict of structured data. It is NOT meant to be
    shown to the user verbatim -- per the assignment requirement, whatever
    calls this function must rephrase/summarize the result in natural language.
    """
    url = f"{ENSEMBL_BASE_URL}/lookup/symbol/{species}/{symbol}"
    params = {"content-type": "application/json"}

    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return {"error": f"Could not look up gene '{symbol}': {e}"}

    data = response.json()

    # Ensembl's raw response has more fields than we need; we pull out just
    # the ones useful for a natural-language summary.
    return {
        "symbol": data.get("display_name", symbol),
        "description": data.get("description", "No description available."),
        "biotype": data.get("biotype", "unknown"),
        "chromosome": data.get("seq_region_name", "unknown"),
        "start": data.get("start"),
        "end": data.get("end"),
        "strand": data.get("strand"),
    }


if __name__ == "__main__":
    # Quick manual test -- run this file directly to sanity-check the API call
    # before wiring it into the chat app at all.
    #   python services/gene_lookup.py
    import json

    for test_symbol in ["daf-16", "unc-13", "NOTAREALGENE123"]:
        print(f"\n--- Looking up {test_symbol} ---")
        result = lookup_gene(test_symbol)
        print(json.dumps(result, indent=2))