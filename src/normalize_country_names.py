"""Normalise les anciens noms de pays dans les fichiers de données internationaux."""

from pathlib import Path

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
OUTPUT_DIR = DATA_DIR / "processed"
CSV_NAME_COLUMNS = {
    "results.csv": ("home_team", "away_team", "country"),
    "goalscorers.csv": ("home_team", "away_team", "team"),
    "shootouts.csv": ("home_team", "away_team", "winner"),
}


def main() -> None:
    former_names = pd.read_csv(DATA_DIR / "former_names.csv")
    required_mapping_columns = {"former", "current"}
    missing_mapping_columns = required_mapping_columns - set(former_names.columns)
    if missing_mapping_columns:
        raise ValueError(
            f"former_names.csv manque les colonnes: {sorted(missing_mapping_columns)}"
        )

    name_mapping = dict(zip(former_names["former"], former_names["current"]))
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for filename, name_columns in CSV_NAME_COLUMNS.items():
        input_path = DATA_DIR / filename
        if not input_path.exists():
            raise FileNotFoundError(f"Fichier introuvable: {input_path}")

        dataframe = pd.read_csv(input_path)
        missing_name_columns = set(name_columns) - set(dataframe.columns)
        if missing_name_columns:
            raise ValueError(
                f"{filename} manque les colonnes: {sorted(missing_name_columns)}"
            )

        changed_values = 0
        for column in name_columns:
            original = dataframe[column]
            normalized = original.replace(name_mapping)
            changed_values += int(original.ne(normalized).sum())
            dataframe[column] = normalized

        output_path = OUTPUT_DIR / filename
        dataframe.to_csv(output_path, index=False)
        print(
            f"{filename}: {changed_values} valeurs remplacées. "
            f"Sauvegardé dans {output_path}."
        )

    print(f"{len(name_mapping)} anciens noms chargés depuis former_names.csv.")


if __name__ == "__main__":
    main()
