# Maintenance Applicative – Gestion de Tâches

## Architecture du projet

Voici l’organisation des fichiers :
---
```
.
├── main.py # Point d’entrée CLI
├── models.py # Définition du modèle Task (domaine)
├── service.py # Logique métier de gestion de tâches (ajout, suppression, recherche…)
├── storage.py # Abstraction de persistance + implémentation JSON & mock
├── tasks.json # Fichier de persistance des tâches (utilisé par défaut en prod)
├── tests/ # Dossier des tests unitaires (service, persistance, CLI…)
│ ├── test_service.py
│ ├── test_storage.py
│ └── test_cli.py
├── README.md
└── AUTHORS

```
---

## Architecture et choix techniques

Le projet respecte les principes **SOLID** :

- **Single Responsibility Principle (SRP)** : chaque module/fichier a une seule responsabilité (modèle, persistance, métier, CLI).
- **Open/Closed Principle** : l’application est ouverte à l’extension (ex : ajouter un backend base de données) sans modification des classes existantes.
- **Liskov Substitution Principle** : toute implémentation de la persistance peut remplacer une autre sans casser la logique métier.
- **Interface Segregation Principle** : la logique métier dépend d’une interface de persistance, pas d’une implémentation concrète.
- **Dependency Inversion Principle (DIP)** : la couche métier ne dépend que de l’abstraction, jamais d’une technologie particulière.

J’ai aussi appliqué :
- **DRY** : pas de duplication de code, tout est factorisé.
- **KISS** : chaque fonction est courte, claire, et fait une seule chose.

**La persistance** est gérée par une interface abstraite : il suffit de remplacer `JsonStorage` par une autre classe qui respecte l’interface pour changer le backend.  
**La logique métier** utilise des fonctions pures, de l’immuabilité, et les outils fonctionnels Python (`map`, `filter`, compréhensions).

## Choix de conception

Pourquoi MockStorage ? Pour isoler la logique métier des effets de bord et rendre les tests fiables, rapides et indépendants du système de fichiers.

Découpage modulaire : pour pouvoir évoluer (ajout d’un backend base de données, API REST, etc.) ou tester chaque couche indépendamment.

Dépendance inversée : l’application n’est jamais liée à une technologie de stockage particulière.

## Étendre l’application

Pour ajouter un autre backend (par exemple une base de données SQL), il suffit d’implémenter l’interface StorageBackend et de remplacer dans main.py :

```python
from storage import SQLStorage  #nouvelle implementation

service = TaskService(SQLStorage())
```

---

## Utilisation

### Lancer l’application

```bash
python main.py add "Nouvelle tâche"
python main.py list
python main.py remove 1
python main.py find "mot-clé"
```

### Afficher l'aide

```bash
python main.py --help
```

### Lancer les tests unitaires

```bash
pip install pytest
python -m pytest
```
### Vérifier la couverture de tests (optionnel)

```bash
pip install coverage
coverage run -m pytest
coverage report
```
## Auteurs

- Touhami BOUGHRARA touhami.boughrara@etu.univ-lyon1.fr