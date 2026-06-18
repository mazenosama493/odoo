from odoo import models, fields, api    
from odoo.exceptions import ValidationError





class SaleOrder(models.Model):
    _inherit = 'sale.order'


    property_id = fields.Many2one('property', string="Property")

    def action_confirm(self):
        for order in self:
            if not order.property_id:
                raise ValidationError("Please select a property before confirming the sale order.")

        return super(SaleOrder, self).action_confirm()

