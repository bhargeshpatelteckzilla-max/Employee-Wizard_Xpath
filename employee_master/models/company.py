from odoo import models, fields


class EmployeeCompany(models.Model):
    _name = 'employee.company'
    _description = 'Employee Company'

    company_name = fields.Char(string="Company Name")
    position = fields.Char(string="Position")

    employee_id = fields.Many2one(
        'employee.master',
        string="Employee"
    )

    project_ids = fields.Many2many(
        'project.project',
        string="Projects"
    )


