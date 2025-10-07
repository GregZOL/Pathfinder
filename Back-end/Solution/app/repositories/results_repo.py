from __future__ import annotations

from pathlib import Path
from typing import Optional
import json
from ..schemas.analysis_outputs import AnalysisResult


class ResultsRepository:
    """
    But / Utilité :
        Stocke et retrouve les résultats d'analyse sous forme de fichiers JSON individuels.

    Conditions d'utilisation (préconditions) :
        Accès écriture.

    Entrées :
        data_dir (Path) : racine pour le stockage.

    Sorties :
        Fichiers `results/<analysis_id>.json`.

    Effets de bord :
        Ecrit/relit des JSON.

    Exceptions :
        IOError si FS non accessible.
    """

    def __init__(self, data_dir: Path) -> None:
        self.root = Path(data_dir) / "results"
        self.root.mkdir(parents=True, exist_ok=True)

    def save(self, result: AnalysisResult) -> None:
        """
        But / Utilité :
            Persiste un AnalysisResult sous son ID.

        Conditions d'utilisation (préconditions) :
            `result.analysis_id` non vide.

        Entrées :
            result (AnalysisResult) : objet à sauvegarder.

        Sorties :
            None

        Effets de bord :
            Ecrit un fichier JSON.

        Exceptions :
            IOError possible.
        """
        path = self.root / f"{result.analysis_id}.json"
        path.write_text(result.model_dump_json(indent=2, ensure_ascii=False))

    def get(self, analysis_id: str) -> Optional[AnalysisResult]:
        """
        But / Utilité :
            Récupère un résultat via son ID.

        Conditions d'utilisation (préconditions) :
            Fichier doit exister.

        Entrées :
            analysis_id (str)

        Sorties :
            AnalysisResult|None

        Effets de bord :
            Lit un fichier JSON.

        Exceptions :
            JSONDecodeError si fichier corrompu.
        """
        path = self.root / f"{analysis_id}.json"
        if not path.exists():
            return None
        data = json.loads(path.read_text())
        return AnalysisResult.model_validate(data)

