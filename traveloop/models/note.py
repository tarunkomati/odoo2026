from odoo import models, fields

class TraveloopNote(models.Model):
    _name = 'traveloop.note'
    _description = 'Traveloop Note / Journal'
    _order = 'date desc'

    trip_id = fields.Many2one('traveloop.trip', string='Trip', required=True, ondelete='cascade')
    name = fields.Char(string='Title', required=True)
    content = fields.Html(string='Journal Entry')
    date = fields.Date(string='Date', default=fields.Date.context_today)
