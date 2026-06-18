{
    'name': 'To-Do App',
    'version': '1.0',
    'category': 'Tools',
    'depends': ['base', 'sale_management','mail'],
    'data': ['views/base_menu.xml','views/property_view.xml','views/sales_order_view.xml','views/client_view.xml','security/ir.model.access.csv','views/owner_view.xml','views/tag_view.xml'],
    'assets': {
        'web.assets_backend': [
            'todo_app/static/src/css/property.css',
            'todo_app/static/src/js/property.js'
        ]
    },
    'installable': True,
    'application': True,

}