{
    'name': 'Employee Master',
    'version': '1.0',
    'depends': ['base', 'project'],
    'data': [
        'security/ir.model.access.csv',
        'views/employee_views.xml',
        'wizard/family_wizard_view.xml',

    ],
    'installable': True,
    'application': True,
}