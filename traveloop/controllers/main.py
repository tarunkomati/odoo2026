from odoo import http
from odoo.http import request

class TraveloopController(http.Controller):

    @http.route('/traveloop/share/<string:token>', type='http', auth="public", website=True)
    def shared_trip(self, token, **kw):
        # Find trip by token
        trip = request.env['traveloop.trip'].sudo().search([('share_token', '=', token)], limit=1)
        
        if not trip:
            return request.render('website.page_404')
            
        # Ensure it is set to public or the owner is viewing
        if trip.visibility != 'public' and request.env.user != trip.user_id:
            return request.render('website.403')
            
        values = {
            'trip': trip,
            'stops': trip.stop_ids,
        }
        return request.render('traveloop.public_trip_page', values)
