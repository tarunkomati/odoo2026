from odoo import models, fields

class TraveloopActivity(models.Model):
    _name = 'traveloop.activity'
    _description = 'Traveloop Activity'

    name = fields.Char(string='Activity Name', required=True)
    stop_id = fields.Many2one('traveloop.itinerary.stop', string='Itinerary Stop', required=True, ondelete='cascade')
    
    category = fields.Selection([
        ('adventure', 'Adventure'),
        ('food', 'Food & Dining'),
        ('sightseeing', 'Sightseeing'),
        ('shopping', 'Shopping'),
        ('nightlife', 'Nightlife'),
        ('transport', 'Transport'),
        ('accommodation', 'Accommodation'),
        ('other', 'Other')
    ], string='Category', default='sightseeing')
    
    cost = fields.Float(string='Estimated Cost', default=0.0)
    duration = fields.Float(string='Duration (Hours)')
    
    description = fields.Text(string='Description/Notes')
    
    date = fields.Datetime(string='Scheduled Time')
