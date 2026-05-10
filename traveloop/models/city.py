from odoo import models, fields

class TraveloopCity(models.Model):
    _name = 'traveloop.city'
    _description = 'Traveloop City / Destination'

    name = fields.Char(string='City Name', required=True)
    country_id = fields.Many2one('res.country', string='Country')
    description = fields.Text(string='Description')
    
    popularity_score = fields.Integer(string='Popularity Score (1-10)', default=5)
    estimated_cost_index = fields.Selection([
        ('low', '$ - Budget'),
        ('medium', '$$ - Moderate'),
        ('high', '$$$ - Expensive'),
        ('luxury', '$$$$ - Luxury')
    ], string='Cost Index', default='medium')
    
    image = fields.Image(string='City Image', max_width=1024, max_height=1024)
