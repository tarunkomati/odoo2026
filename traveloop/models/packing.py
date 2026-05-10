from odoo import models, fields

class TraveloopPackingItem(models.Model):
    _name = 'traveloop.packing.item'
    _description = 'Traveloop Packing Item'

    trip_id = fields.Many2one('traveloop.trip', string='Trip', required=True, ondelete='cascade')
    name = fields.Char(string='Item Name', required=True)
    
    category = fields.Selection([
        ('clothing', 'Clothing'),
        ('electronics', 'Electronics'),
        ('documents', 'Documents'),
        ('essentials', 'Essentials'),
        ('toiletries', 'Toiletries'),
        ('other', 'Other')
    ], string='Category', default='clothing')
    
    is_packed = fields.Boolean(string='Packed?', default=False)
