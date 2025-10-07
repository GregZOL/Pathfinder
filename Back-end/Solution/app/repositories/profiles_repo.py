from __future__ import annotations

from pathlib import Path
from typing import Dict, List
import json
from ..schemas.profiles import LinkedInProfileIn


class ProfilesRepository:
    """
    But / Utilité :
        Gère la persistance des profils de référence en JSONL et l'accès lecture.

    Conditions d'utilisation (préconditions) :
        Accès en écriture au DATA_DIR.

    Entrées :
        Répertoire data passé au constructeur.

    Sorties :
        Fichiers `profiles.jsonl` et API de lecture/ingestion.

    Effets de bord :
        Ecrit/append des lignes JSON.

    Exceptions :
        IOError si FS non accessible.
    """

    def __init__(self, data_dir: Path) -> None:
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.file = self.data_dir / "profiles.jsonl"  # file (Path): chemin stockage; utilisé localement

    def ingest(self, items: List[LinkedInProfileIn]) -> Dict[str, int]:
        """
        But / Utilité :
            Ingère (upsert) une liste de profils. Déduplique par `profile_id`.

        Conditions d'utilisation (préconditions) :
            `items` non vide.

        Entrées :
            items (List[LinkedInProfileIn])

        Sorties :
            Dict[str,int] : nb_inserted, nb_updated.

        Effets de bord :
            Ecrit le fichier JSONL (réécriture complète pour simplicité).

        Exceptions :
            IOError possibles.
        """
        existing = {p["profile_id"]: p for p in self.load_all()}
        inserted = 0
        updated = 0
        for it in items:
            d = json.loads(it.model_dump_json())
            if d["profile_id"] in existing:
                existing[d["profile_id"]] = d
                updated += 1
            else:
                existing[d["profile_id"]] = d
                inserted += 1
        with self.file.open("w", encoding="utf-8") as f:
            for p in existing.values():
                f.write(json.dumps(p, ensure_ascii=False) + "\n")
        return {"inserted": inserted, "updated": updated}

    def load_all(self) -> List[Dict]:
        """
        But / Utilité :
            Charge l'ensemble des profils depuis le JSONL.

        Conditions d'utilisation (préconditions) :
            Fichier peut ne pas exister (renvoie []).

        Entrées :
            None

        Sorties :
            List[Dict] : profils.

        Effets de bord :
            Aucun.

        Exceptions :
            JSONDecodeError si fichier corrompu.
        """
        if not self.file.exists():
            return []
        res: List[Dict] = []
        with self.file.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                res.append(json.loads(line))
        return res

