{
    'name': 'Traveloop',
    'version': '1.0',
    'summary': 'Intelligent Travel Planning Platform',
    'description': """
Traveloop: A modern, premium travel planning application for creating trips, managing itineraries, budgeting, and packing checklists.
    """,
    'category': 'Productivity/Travel',
    'author': 'Hackathon Team',
    'website': 'https://traveloop.demo',
    'license': 'LGPL-3',
    'depends': ['base', 'web', 'mail', 'website'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/trip_views.xml',
        'views/city_activity_views.xml',
        'views/menu_views.xml',
        'views/assets.xml',
        'views/client_action.xml',
        'views/website_templates.xml',
        'data/demo_data.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'traveloop/static/src/css/style.scss',
            'traveloop/static/src/xml/**/*',
            'traveloop/static/src/js/**/*',
        ],
    },
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
