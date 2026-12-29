from django.contrib.staticfiles.finders import find
from django.test import TestCase
from django.urls import reverse


class CafePageTests(TestCase):
    def test_pages_render(self):
        pages = {
            'home': 'index.html',
            'menu': 'menu.html',
            'about': 'about.html',
            'reservations': 'reservations.html',
            'contact': 'contact.html',
        }

        for route_name, page_name in pages.items():
            with self.subTest(page=page_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, f'cafe/{page_name}')
                self.assertTemplateUsed(response, 'cafe/base.html')
                self.assertContains(response, 'href="/static/cafe/css/style.css"')
                self.assertContains(response, 'src="/static/cafe/js/script.js"')
                self.assertContains(response, 'id="site-nav"')
                self.assertContains(response, 'class="site-footer"')

    def test_frontend_assets_are_discoverable(self):
        assets = [
            'cafe/css/style.css',
            'cafe/js/script.js',
            'cafe/js/menu.js',
            'cafe/assets/images/cafe-counter.jpg',
            'cafe/assets/images/cafe-interior.jpg',
            'cafe/assets/images/cafe-table.jpg',
            'cafe/assets/images/drink-americano.jpg',
            'cafe/assets/images/drink-cappuccino.jpg',
            'cafe/assets/images/drink-matcha.jpg',
        ]

        for asset in assets:
            with self.subTest(asset=asset):
                self.assertIsNotNone(find(asset))

    def test_page_navigation_uses_named_routes(self):
        response = self.client.get(reverse('menu'))
        self.assertContains(response, 'href="/#about"')
        self.assertContains(response, 'href="/#drinks"')
        self.assertContains(response, f'href="{reverse("menu")}"')

        response = self.client.get(reverse('home'))
        self.assertContains(response, f'href="{reverse("reservations")}"')
