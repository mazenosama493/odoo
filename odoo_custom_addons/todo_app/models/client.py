from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Client(models.Model):
    _name = 'client'
    _inherit ='owner'
    _description = 'Client'

    email = fields.Char(string='Email', required=True)
    phone = fields.Char(string='Phone')

    @api.constrains('email')
    def _check_email(self):
        for record in self:
            if record.email and not '@' in record.email:
                raise ValidationError("Invalid email address.")