from django.shortcuts import render, get_object_or_404, redirect
from django.db import OperationalError

from .models import Product


def index(request):
    context = {
        "headline": "Meillur Storefront",
        "subheadline": "Une mini app vitrine pour présenter vos produits en quelques clics.",
        "features": [
            "Catalogue simple avec cartes produits",
            "Section témoignages pour rassurer vos visiteurs",
            "CTA clair pour vous contacter rapidement",
        ],
        "products": [
            {"name": "Pack Découverte", "price": "29 €", "tag": "Nouveau", "desc": "Idéal pour tester votre audience."},
            {"name": "Abonnement Pro", "price": "79 €", "tag": "Populaire", "desc": "Tout ce qu'il faut pour vendre en ligne."},
            {"name": "Coaching Express", "price": "49 €", "tag": "Service", "desc": "30 minutes pour booster votre offre."},
        ],
        "testimonials": [
            {"author": "Camille", "role": "Créatrice", "quote": "On met en ligne en moins d'une heure, c'est parfait."},
            {"author": "Yanis", "role": "Consultant", "quote": "La page est claire et donne envie de cliquer."},
        ],
    }
    return render(request, "main/index.html", context)


def about(request):
    story = {
        "title": "Pourquoi Meillur ?",
        "body": (
            "Une mini app pour présenter rapidement un produit, un service ou une offre. "
            "Pas besoin d'outils complexes : tout tient en une page lisible, responsive et facile à éditer."
        ),
        "values": ["Clarté", "Simplicité", "Conversion"],
    }
    return render(request, "main/about.html", {"story": story})


def contact(request):
    success = False
    if request.method == "POST":
        success = True  # Mini feedback; brancher un vrai backend plus tard si besoin.
    return render(request, "main/contact.html", {"success": success})


def ecommerce(request):
    context = {
        "hero": {
            "title": "E-commerce plus complet que les packs classiques",
            "subtitle": "Multi-devise, paiement sécurisé, SEO prêt et automatisations incluses.",
            "cta_primary": "Demander une démo",
            "cta_secondary": "Voir les packs",
        },
        "usp": [
            "Paiements Stripe/PayPal + virement + paiement à la livraison.",
            "Catalogues multi-variantes (tailles, couleurs) avec stock en temps réel.",
            "SEO prêt : balises, sitemap, microdonnées produit.",
            "Performance CDN + cache, prêt pour 99.9% dispo.",
            "Notifications email + Slack/WhatsApp via webhook.",
            "Tableau de bord commandes + exports CSV.",
        ],
        "packs": [
            {
                "name": "Launch",
                "price": "39 €/mois",
                "badge": "Rapide",
                "items": [
                    "Jusqu'à 50 produits",
                    "Paiement Stripe / PayPal",
                    "Frais de port configurables",
                    "SEO de base",
                ],
            },
            {
                "name": "Scale",
                "price": "89 €/mois",
                "badge": "Populaire",
                "items": [
                    "Produits illimités",
                    "Bundles et codes promo",
                    "Multi-devise, multi-TVA",
                    "Notifications Slack/Email",
                    "Rapports ventes hebdo",
                ],
            },
            {
                "name": "Enterprise",
                "price": "Sur mesure",
                "badge": "Premium",
                "items": [
                    "SLA 99.9% + support prioritaire",
                    "Headless possible (API GraphQL/REST)",
                    "Intégration ERP/CRM",
                    "Audit sécurité + perf",
                ],
            },
        ],
        "assurance": [
            "RGPD + gestion consentement cookies.",
            "Monitoring uptime + alertes incident.",
            "Backups quotidiens et restauration guidée.",
        ],
    }
    return render(request, "main/ecommerce.html", context)


# --- E-commerce mini ---
SAMPLE_PRODUCTS = [
    {
        "name": "T-shirt Meillur",
        "slug": "tshirt-meillur",
        "price": 24.90,
        "description": "Coton bio, logo minimal. Parfait pour les fans.",
        "badge": "Best-seller",
        "image_url": "https://dummyimage.com/600x400/0ea5e9/ffffff&text=T-shirt",
    },
    {
        "name": "Tote bag créatif",
        "slug": "tote-bag-creatif",
        "price": 14.00,
        "description": "Solide et léger pour vos courses ou vos laptops.",
        "badge": "Nouveau",
        "image_url": "https://dummyimage.com/600x400/22c55e/ffffff&text=Tote",
    },
    {
        "name": "Sweat capuche",
        "slug": "sweat-capuche",
        "price": 49.00,
        "description": "Coupe unisexe, intérieur doux, impression durable.",
        "badge": "Confort",
        "image_url": "https://dummyimage.com/600x400/8b5cf6/ffffff&text=Sweat",
    },
]


def _get_products_queryset():
    try:
        return list(Product.objects.all())
    except OperationalError:
        # Pas encore migré : on retombe sur des données fictives.
        return []


def product_list(request):
    products = _get_products_queryset()
    from_db = bool(products)
    if not products:
        products = SAMPLE_PRODUCTS
    return render(request, "main/shop_list.html", {"products": products, "from_db": from_db})


def product_detail(request, slug):
    products = _get_products_queryset()
    from_db = bool(products)
    if from_db:
        product = get_object_or_404(Product, slug=slug)
    else:
        product = next((p for p in SAMPLE_PRODUCTS if p["slug"] == slug), None)
        if not product:
            return redirect("shop")
    return render(request, "main/shop_detail.html", {"product": product, "from_db": from_db})


def cart_view(request):
    cart = request.session.get("cart", {})
    products = _get_products_queryset()
    from_db = bool(products)
    lookup = {p.slug if from_db else p["slug"]: p for p in (products or SAMPLE_PRODUCTS)}

    items = []
    total = 0
    for slug, qty in cart.items():
        prod = lookup.get(slug)
        if not prod:
            continue
        price = float(prod.price) if from_db else float(prod["price"])
        total += price * qty
        items.append(
            {
                "slug": slug,
                "name": prod.name if from_db else prod["name"],
                "price": price,
                "qty": qty,
                "subtotal": price * qty,
            }
        )
    return render(request, "main/cart.html", {"items": items, "total": total})


def cart_add(request, slug):
    cart = request.session.get("cart", {})
    cart[slug] = cart.get(slug, 0) + 1
    request.session["cart"] = cart
    request.session.modified = True
    return redirect("cart")


def cart_clear(request):
    request.session["cart"] = {}
    return redirect("cart")
