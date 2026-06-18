from odoo import models, fields, api
from odoo.exceptions import ValidationError



class Owner(models.Model):
    _name = 'owner'

    name = fields.Char(required=True, default="New Owner", size=100)
    email = fields.Char()
    phone = fields.Char()
    properties_ids = fields.One2many('property','owner_id', string='Properties')

    _sql_constraints = [('unique_owner_name', 'UNIQUE("name")', 'The name of the owner must be unique.')]

    @api.constrains('email')
    def _check_email(self):
        for rec in self:
            if rec.email and '@' not in rec.email:
                raise ValidationError("Email must contain '@' symbol.")
            

    @api.constrains('phone')
    def _check_phone(self):
        for rec in self:
            if rec.phone and not rec.phone.isdigit():
                raise ValidationError("Phone number must contain only digits.")