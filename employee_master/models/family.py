from odoo import models, fields


class EmployeeFamily(models.Model):
    _name = 'employee.family'
    _description = 'Employee Family'

    name = fields.Char(string="Family Member Name")
    relation = fields.Selection([
        ('father', 'Father'),
        ('mother', 'Mother'),
        ('wife', 'Wife'),
        ('husband', 'Husband'),
        ('child', 'Child')
    ], string="Relation")

    age = fields.Integer(string="Age")

    employee_id = fields.Many2one(
        'employee.master',
        string="Employee"
    )