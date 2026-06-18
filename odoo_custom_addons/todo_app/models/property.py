from odoo import models, fields, api
from odoo.exceptions import ValidationError


class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line'

    area = fields.Float(string='Area')
    property_id = fields.Many2one('property', string='Property', ondelete='cascade', index=True, copy=False)



class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(required=True, default="New Property", size=100)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date()
    expected_price = fields.Float(digits=(12,2), tracking=True)
    price = fields.Float(digits=(12,2), tracking=True)
    difference = fields.Float(compute='_compute_difference', store=True, tracking=True)
    bedrooms = fields.Integer()
    facades = fields.Integer()
    living_area = fields.Integer()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garage = fields.Boolean()
    garden_orientation = fields.Selection([
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west', 'West'),
    ], default='north')
    
    owner_id = fields.Many2one('owner', string='Owner', ondelete='set null', index=True, copy=False)
    owner_name = fields.Char(related='owner_id.name', string='Owner Name', readonly=True)
    tag_ids = fields.Many2many('tags', string='Tags')
    
    line_ids = fields.One2many('property.line','property_id', string='Property Line')
    
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('cancelled', 'Cancelled')
    ], default='draft', required=True)

    _sql_constraints = [('unique_property_name', 'UNIQUE("name")', 'The name of the property must be unique.')]

    @api.depends('expected_price', 'price')
    def _compute_difference(self):
        for rec in self:
            rec.difference = (rec.expected_price or 0.0) - (rec.price or 0.0)

    @api.onchange('expected_price', 'price')
    def _onchange_price(self):
        if self.expected_price and self.price:
            self.difference = self.expected_price - self.price
        else:
            self.difference = 0.0
        return {
            'warning': {
                'title': "Price Change",
                'message': "The difference has been updated based on the expected price and actual price.",
                'type': 'notification',
            }
        }

    @api.model_create_multi
    def create(self, vals_list):
        for rec in vals_list:
            if 'name' in rec and rec['name'] == 'mazen':
                raise ValidationError("The name of the property cannot be 'mazen'. Please provide a unique name.")
        return super(Property, self).create(vals_list)

    def write(self, vals):
        if 'name' in vals and vals['name'] == 'mazen':
            raise ValidationError("The name of the property cannot be 'mazen'. Please provide a unique name.")
        return super(Property, self).write(vals)

    def unlink(self):
        for rec in self:
            if rec.name == 'New Property':
                raise ValidationError("The property with the name 'New Property' cannot be deleted.")
        return super(Property, self).unlink()

    def action_set_draft(self):
        for rec in self:
            if rec.state == 'sold':
                raise ValidationError("Cannot set a sold property back to draft.")
            rec.state = 'draft'

    def action_set_pending(self):
        for rec in self:
            if rec.state == 'sold':
                raise ValidationError("Cannot set a sold property to pending.")
            rec.state = 'pending'

    def action_set_cancelled(self):
        for rec in self:
            rec.state = 'cancelled'

    def action_set_sold(self):
        for rec in self:
            rec.state = 'sold'