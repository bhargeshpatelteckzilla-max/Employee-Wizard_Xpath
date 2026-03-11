{
    'name': 'Employee Master',
    'version': '1.0',
    'depends': ['base', 'project'],   # add project here
    'data': [
        'security/ir.model.access.csv',
        'views/employee_views.xml',
    ],
    'installable': True,
    'application': True,
}