from odoo import models, fields, api
from odoo.exceptions import ValidationError



class Tags(models.Model):
    _name = 'tags'

    name = fields.Char(required=True, default="New Tag", size=100)



    _sql_constraints = [('unique_tag_name', 'UNIQUE("name")', 'The name of the tag must be unique.')]