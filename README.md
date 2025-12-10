# Meillur - Mini E-commerce Storefront

Une application Django moderne et responsive pour présenter et vendre des produits en ligne. Conçue avec un design élégant, entièrement responsive et optimisée pour mobile.

## ✨ Fonctionnalités

- **🛒 Boutique complète** : Catalogue de produits avec images, descriptions et prix
- **🛍️ Panier d'achat** : Système de panier persistant avec sessions Django
- **📱 Design responsive** : Interface moderne adaptée à tous les appareils
- **🎨 UI/UX moderne** : Animations fluides, effets de survol sophistiqués
- **🔧 Administration** : Interface d'admin Django pour gérer les produits
- **📧 Contact** : Formulaire de contact intégré
- **🌐 Multilingue** : Interface en français

## 🚀 Installation rapide

### Prérequis
- Python 3.13+
- Pipenv (gestionnaire d'environnement virtuel)

### Étapes d'installation

1. **Cloner le projet**
   ```bash
   git clone <repository-url>
   cd storefront
   ```

2. **Installer les dépendances**
   ```bash
   pipenv install
   ```

3. **Appliquer les migrations**
   ```bash
   pipenv run python manage.py migrate
   ```

4. **Créer un superutilisateur (optionnel)**
   ```bash
   pipenv run python manage.py createsuperuser
   ```

5. **Lancer le serveur**
   ```bash
   pipenv run python manage.py runserver
   ```

6. **Accéder à l'application**
   - Site principal : http://127.0.0.1:8000/playground/
   - Administration : http://127.0.0.1:8000/admin/

## 📋 Utilisation

### Navigation
- **Accueil** : Page d'accueil avec présentation
- **E-commerce** : Description des fonctionnalités e-commerce
- **Boutique** : Catalogue des produits
- **Panier** : Gestion du panier d'achat
- **À propos** : Informations sur l'entreprise
- **Contact** : Formulaire de contact

### Gestion des produits
1. Accédez à l'admin : http://127.0.0.1:8000/admin/
2. Utilisateur par défaut : `admin` / `admin123`
3. Ajoutez/modifiez/supprimez des produits

### Fonctionnalités du panier
- Ajouter des produits depuis la boutique
- Voir le contenu du panier
- Modifier les quantités
- Vider le panier

## 🛠️ Technologies utilisées

- **Backend** : Django 6.0
- **Base de données** : SQLite3
- **Frontend** : HTML5, CSS3 (vanilla), JavaScript
- **Styling** : CSS Grid, Flexbox, CSS Variables
- **Responsive** : Media Queries, Clamp()
- **Animations** : CSS Transitions, Transforms

## 📁 Structure du projet

```
storefront/
├── db.sqlite3                 # Base de données
├── manage.py                  # Script de gestion Django
├── Pipfile                    # Dépendances Python
├── Pipfile.lock              # Lock des dépendances
├── mysite/                   # Configuration principale
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── playground/               # Application principale
    ├── models.py             # Modèles de données
    ├── views.py              # Logique métier
    ├── urls.py               # Configuration des URLs
    ├── admin.py              # Configuration admin
    ├── apps.py               # Configuration app
    ├── tests.py              # Tests
    └── templates/            # Templates HTML
        └── main/
            ├── base.html     # Template de base
            ├── index.html    # Page d'accueil
            ├── about.html    # À propos
            ├── contact.html  # Contact
            ├── ecommerce.html# E-commerce
            ├── shop_list.html# Boutique
            ├── shop_detail.html# Détail produit
            └── cart.html     # Panier
```

## 🎨 Fonctionnalités design

### Responsive Design
- **Mobile-first** : Optimisé pour mobile avant desktop
- **Breakpoints** : Adapté à toutes les tailles d'écran
- **Navigation** : Menu hamburger animé sur mobile

### Animations & Interactions
- **Hover effects** : Transformations et ombres dynamiques
- **Shimmer effects** : Animations de brillance sur les boutons
- **Smooth transitions** : Transitions fluides sur tous les éléments
- **Backdrop blur** : Header avec effet de flou

### Accessibilité
- **Contraste** : Couleurs optimisées pour la lisibilité
- **Navigation** : Clavier et écran accessible
- **Responsive images** : Images adaptées aux appareils

## 🔧 Personnalisation

### Modifier les couleurs
Éditez les variables CSS dans `playground/templates/main/base.html` :
```css
:root {
    --bg: #0f172a;           /* Fond principal */
    --accent: #22c55e;       /* Couleur d'accent */
    --text: #e2e8f0;         /* Texte principal */
    --card: #1f2937;         /* Fond des cartes */
}
```

### Ajouter des produits
Via l'interface admin ou directement en base :
```python
from playground.models import Product
Product.objects.create(
    name="Nouveau Produit",
    price=29.99,
    description="Description du produit",
    image_url="https://example.com/image.jpg"
)
```

### Étendre les fonctionnalités
- **Authentification utilisateur** : Ajouter django-allauth
- **Paiements** : Intégrer Stripe ou PayPal
- **Emails** : Configurer django-mail
- **SEO** : Ajouter django-meta

## 🐛 Dépannage

### Problèmes courants

**Le panier ne fonctionne pas**
- Vérifiez que les sessions sont activées dans settings.py
- Assurez-vous que les migrations sont appliquées

**Images ne s'affichent pas**
- Vérifiez les URLs des images dans l'admin
- Utilisez des URLs HTTPS pour éviter les erreurs de sécurité

**Erreur 500**
- Vérifiez les logs du serveur Django
- Assurez-vous que toutes les dépendances sont installées

### Commandes utiles

```bash
# Créer de nouvelles migrations
pipenv run python manage.py makemigrations

# Appliquer les migrations
pipenv run python manage.py migrate

# Collecter les fichiers statiques (pour production)
pipenv run python manage.py collectstatic

# Lancer les tests
pipenv run python manage.py test
```

## 📄 Licence

Ce projet est open-source et disponible sous licence MIT.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Ouvrir une issue pour signaler un bug
- Proposer des améliorations via une pull request
- Suggérer de nouvelles fonctionnalités

## 📞 Support

Pour toute question ou support :
- Ouvrez une issue sur GitHub
- Contactez via le formulaire du site

---

**Construit avec ❤️ et Django**
