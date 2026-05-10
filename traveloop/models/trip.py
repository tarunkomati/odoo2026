import uuid
from odoo import models, fields, api

class TraveloopTrip(models.Model):
    _name = 'traveloop.trip'
    _description = 'Traveloop Trip'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Trip Name', required=True, tracking=True)
    description = fields.Text(string='Description')
    user_id = fields.Many2one('res.users', string='Owner', default=lambda self: self.env.user, required=True, tracking=True)
    
    date_start = fields.Date(string='Start Date', tracking=True)
    date_end = fields.Date(string='End Date', tracking=True)
    
    cover_image = fields.Image(string="Cover Image", max_width=1024, max_height=1024)
    
    visibility = fields.Selection([
        ('private', 'Private'),
        ('public', 'Public')
    ], string='Visibility', default='private', tracking=True)
    
    state = fields.Selection([
        ('planning', 'Planning'),
        ('upcoming', 'Upcoming'),
        ('ongoing', 'Ongoing'),
        ('completed', 'Completed')
    ], string='Status', default='planning', tracking=True)

    share_token = fields.Char(string='Share Token', readonly=True, copy=False)
    
    # Relationships
    stop_ids = fields.One2many('traveloop.itinerary.stop', 'trip_id', string='Itinerary Stops')
    packing_item_ids = fields.One2many('traveloop.packing.item', 'trip_id', string='Packing Checklist')
    note_ids = fields.One2many('traveloop.note', 'trip_id', string='Travel Notes')
    
    # Computed Budget Fields
    budget_estimated = fields.Float(string='Estimated Budget', tracking=True)
    budget_spent = fields.Float(string='Total Spent', compute='_compute_budget_spent', store=True)
    
    @api.depends('stop_ids.activity_ids.cost')
    def _compute_budget_spent(self):
        for trip in self:
            total = 0.0
            for stop in trip.stop_ids:
                total += sum(activity.cost for activity in stop.activity_ids)
            trip.budget_spent = total

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('share_token'):
                vals['share_token'] = str(uuid.uuid4())
        return super().create(vals_list)

    def action_generate_new_token(self):
        for record in self:
            record.share_token = str(uuid.uuid4())
            
    def get_public_url(self):
        self.ensure_one()
        return f'/traveloop/share/{self.share_token}'
