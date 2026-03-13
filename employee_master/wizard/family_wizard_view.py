from odoo import models, fields
class FamilyWizard(models.TransientModel):
    _name = 'family.wizard'
    _description = 'Family Wizard'

    employee_id = fields.Many2one(
        'employee.master',
        string="Employee"
    )

    name = fields.Char(string="Family Member Name")
    relation = fields.Selection([
        ('father', 'Father'),
        ('mother', 'Mother'),
        ('wife', 'Wife'),
        ('husband', 'Husband'),
        ('child', 'Child')
    ], string="Relation")

    age = fields.Integer(string="Age")

    def action_create_family(self):
        self.env['employee.family'].create([{
            'name': self.name,
            'relation': self.relation,
            'age': self.age,
            'employee_id': self.employee_id.id
        }])