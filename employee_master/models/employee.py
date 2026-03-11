from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Employee(models.Model):
    _name = 'employee.master'
    _description = 'Employee Master'

    name = fields.Char(string="Employee Name", required=True)
    age = fields.Integer(string="Age")
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ], string="Gender")

    salary = fields.Float(string="Salary")

    contract_type = fields.Selection([
        ('fixed', 'Fixed'),
        ('flexible', 'Flexible')
    ], string="Contract Type")


    family_ids = fields.One2many(
        'employee.family',
        'employee_id',
        string="Family Members"
    )

    company_ids = fields.One2many(
        'employee.company',
        'employee_id',
        string="Company Details"
    )

    @api.constrains('salary')
    def check_salary(self):
        for rec in self:
            if rec.salary > 10000:
                raise ValidationError("Salary cannot be greater than 10000!")