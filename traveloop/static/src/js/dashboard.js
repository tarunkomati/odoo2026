/** @odoo-module **/

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState, onWillStart } from "@odoo/owl";

export class TraveloopDashboard extends Component {
    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        
        this.state = useState({
            trips: [],
            stats: {
                total_trips: 0,
                total_cities: 0,
                total_spent: 0
            }
        });

        onWillStart(async () => {
            await this.loadData();
        });
    }

    async loadData() {
        // Fetch Trips
        const trips = await this.orm.searchRead("traveloop.trip", [], ["name", "date_start", "state", "cover_image", "budget_spent"]);
        
        // Add boolean for image to help template
        this.state.trips = trips.map(trip => ({
            ...trip,
            has_image: !!trip.cover_image
        }));

        // Fetch Stats
        const totalTrips = trips.length;
        
        const stops = await this.orm.searchRead("traveloop.itinerary.stop", [], ["city_id"]);
        const uniqueCities = new Set(stops.map(s => s.city_id[0])).size;
        
        const totalSpent = trips.reduce((acc, curr) => acc + (curr.budget_spent || 0), 0);

        this.state.stats = {
            total_trips: totalTrips,
            total_cities: uniqueCities,
            total_spent: totalSpent.toFixed(2)
        };
    }

    createTrip() {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "Plan New Trip",
            res_model: "traveloop.trip",
            view_mode: "form",
            views: [[false, "form"]],
            target: "current",
        });
    }

    openTrip(tripId) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "Trip Details",
            res_model: "traveloop.trip",
            res_id: tripId,
            view_mode: "form",
            views: [[false, "form"]],
            target: "current",
        });
    }
}

TraveloopDashboard.template = "traveloop.Dashboard";

// Register as a client action
registry.category("actions").add("traveloop.dashboard", TraveloopDashboard);
