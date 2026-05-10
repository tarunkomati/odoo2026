from odoo import models, fields, api

class TraveloopItineraryStop(models.Model):
    _name = 'traveloop.itinerary.stop'
    _description = 'Traveloop Itinerary Stop'
    _order = 'sequence, date_start'

    trip_id = fields.Many2one('traveloop.trip', string='Trip', ondelete='cascade', required=True)
    city_id = fields.Many2one('traveloop.city', string='City/Destination', required=True)
    
    sequence = fields.Integer(string='Sequence', default=10)
    
    date_start = fields.Date(string='Start Date')
    date_end = fields.Date(string='End Date')
    
    notes = fields.Text(string='Notes')
    
    activity_ids = fields.One2many('traveloop.activity', 'stop_id', string='Activities')
    
    name = fields.Char(compute='_compute_name', store=True)

    @api.depends('city_id', 'date_start')
    def _compute_name(self):
        for stop in self:
            if stop.city_id and stop.date_start:
                stop.name = f"{stop.city_id.name} ({stop.date_start})"
            elif stop.city_id:
                stop.name = stop.city_id.name
            else:
                stop.name = "New Stop"
