import json

from typing import Optional, Dict, Any, List, Iterable

from dataclasses import asdict, dataclass

@dataclass

class contact:
    """@dataclasss indique une classe qui doit recevoir des données
    sans ça les attributs suivant seraient des attributs de classe
    permet d'eviter des __init__ """


    nom: str
    numero: str
    mail: Optional[str] = None
    adresse: Optional[str] = None

    def toDict(self) -> Dict[str, Any]:
        return asdict(self)
    
    @staticmethod
    def fromDict(data: Optional[Dict[str, Any]]) -> Optional["contact"]:
        return contact(
            nom = data.get("nom", ""),
            numero =  data.get("numero", ""),
            mail = data.get("mail"),
            adresse = data.get("adresse"),
            )


class contactManager:

    def __init__(self, contacts: Optional[Iterable[contact]] = None) -> None:
        self._contacts : Dict[str, Any] = {}
        if contacts:
            for c in contacts:
                self.add(c, overwrite = True)

    @staticmethod

    #clé servant d'id pour eviter la casse
    def _key(name: str) -> str:
        return name.strip().casefold()  #equivalent de strim en js, comme lower mais marche aussi avec les accents
    #ajouter un contact$
    def add(self, contact: contact, *, overwrite: bool = False) -> bool:
        k = self._key(contact.nom)

        if not overwrite and k in self._contacts:
            return False
        self._contacts[k] = contact
        return True
    def has(self, name: str) -> bool:
        return self._key(name) in self._contacts
    def get(self, name: str) -> Optional[contact]:
        return self._contacts.get(self._key(name))
    def remove(self, name) -> bool:
        return self._contacts.pop(self._key(name), None) is not None
    
    def update(self, name:str, **fields: Any ) -> bool:
        k = self._key(name)
        contact = self._contacts.get(k)
        if not contact:
            return False
        for attr, value in fields.items():
            if hasattr(contact, attr):
                setattr(contact, attr, value)
        return True

    def list(self, *, sort: bool = True) -> Optional[List[contact]]:
        items = list(self._contacts.values())
        if sort:
            items.sort(key =lambda c: c.nom.casefold())
        return items
    
    def search(self, query:str) -> Optional[List[contact]]:
        q = self._key(query)
        return [c for c in self._contacts.values() if q in c.nom.casefold()]
    
    # manipulation JSON

    def toJsonList(self) -> List[Dict[str, Any]]:
        return [c.toDict() for c in self._contacts.values()]
    def saveJson(self, path: str) -> bool:
        try:
            data = self.toJsonList()
            with open(path, 'w',encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
                return True
        except:
            return False
        
    @classmethod
    def loadJson(cls, path:str) -> 'contactManager':
        manager = cls()
        try:
            with open(path, 'r', encoding='utf-8') as f:
                raw = json.load(f)
            if isinstance (raw, list):
                for entry in raw:
                    if isinstance(entry, dict):
                        manager.add(contact.fromDict(entry), overwrite=True)

        except FileNotFoundError:
            pass
        except json.JSONDecodeError:
            pass
        return manager
    
    # print(__name__)


