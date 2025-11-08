#!/usr/bin/env python3
"""
Cirrus SR22T Flight Route Planner
Generates flight options from KFWQ to nearby airports with restaurants and attractions.
"""

import math
from typing import List, Dict, Tuple
from tabulate import tabulate
from airports_data import HOME_AIRPORT, AIRPORTS


class FlightPlanner:
    """Flight route planner for Cirrus SR22T."""

    # Cirrus SR22T specifications
    CRUISE_SPEED_KNOTS = 185  # Typical cruise speed
    MAX_FLIGHT_TIME_MINUTES = 90  # User preference

    def __init__(self):
        self.home = HOME_AIRPORT

    @staticmethod
    def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
        """
        Calculate great circle distance between two points using Haversine formula.
        Returns distance in nautical miles.
        """
        # Convert to radians
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)

        # Haversine formula
        a = (math.sin(delta_lat / 2) ** 2 +
             math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(delta_lon / 2) ** 2)
        c = 2 * math.asin(math.sqrt(a))

        # Earth's radius in nautical miles
        radius_nm = 3440.065

        return c * radius_nm

    def calculate_flight_time(self, distance_nm: float) -> float:
        """Calculate flight time in minutes based on distance."""
        return (distance_nm / self.CRUISE_SPEED_KNOTS) * 60

    def get_route_info(self, airport: Dict) -> Dict:
        """Calculate route information for a given airport."""
        distance = self.calculate_distance(
            self.home['lat'], self.home['lon'],
            airport['lat'], airport['lon']
        )
        flight_time = self.calculate_flight_time(distance)

        return {
            'airport': airport,
            'distance_nm': round(distance, 1),
            'flight_time_min': round(flight_time, 0),
            'has_restaurants': len(airport.get('restaurants', [])) > 0,
            'has_attractions': len(airport.get('attractions', [])) > 0,
        }

    def get_routes_within_time(self, max_minutes: int = None) -> List[Dict]:
        """Get all routes within the specified flight time."""
        if max_minutes is None:
            max_minutes = self.MAX_FLIGHT_TIME_MINUTES

        routes = []
        for airport in AIRPORTS:
            route_info = self.get_route_info(airport)
            if route_info['flight_time_min'] <= max_minutes:
                routes.append(route_info)

        # Sort by flight time
        routes.sort(key=lambda x: x['flight_time_min'])
        return routes

    def print_route_summary(self, routes: List[Dict]):
        """Print a summary table of routes."""
        print(f"\n{'='*80}")
        print(f"CIRRUS SR22T FLIGHT ROUTES FROM {self.home['code']} - {self.home['name']}")
        print(f"{'='*80}")
        print(f"\nAircraft: Cirrus SR22T")
        print(f"Cruise Speed: {self.CRUISE_SPEED_KNOTS} knots")
        print(f"Max Flight Time: {self.MAX_FLIGHT_TIME_MINUTES} minutes")
        print(f"Found {len(routes)} destinations within range\n")

        # Create summary table
        table_data = []
        for route in routes:
            airport = route['airport']
            table_data.append([
                airport['code'],
                f"{airport['city']}, {airport['state']}",
                f"{route['distance_nm']} nm",
                f"{int(route['flight_time_min'])} min",
                '✓' if route['has_restaurants'] else '',
                '✓' if route['has_attractions'] else '',
            ])

        headers = ['Code', 'Destination', 'Distance', 'Flight Time', 'Dining', 'Attractions']
        print(tabulate(table_data, headers=headers, tablefmt='grid'))

    def print_detailed_route(self, route: Dict):
        """Print detailed information for a specific route."""
        airport = route['airport']

        print(f"\n{'='*80}")
        print(f"{airport['code']} - {airport['name']}")
        print(f"{'='*80}")
        print(f"Location: {airport['city']}, {airport['state']}")
        print(f"Distance: {route['distance_nm']} nautical miles")
        print(f"Estimated Flight Time: {int(route['flight_time_min'])} minutes")
        print(f"FBO: {airport.get('fbo', 'N/A')}")
        print(f"Runway: {airport.get('runway', 'N/A')}")

        if airport.get('restaurants'):
            print(f"\n🍽️  RESTAURANTS & DINING:")
            for restaurant in airport['restaurants']:
                print(f"   • {restaurant}")

        if airport.get('attractions'):
            print(f"\n🎯 ATTRACTIONS:")
            for attraction in airport['attractions']:
                print(f"   • {attraction}")

        if airport.get('notes'):
            print(f"\n📝 NOTES:")
            print(f"   {airport['notes']}")

        print(f"\n{'='*80}\n")

    def get_top_recommendations(self, routes: List[Dict], count: int = 5) -> List[Dict]:
        """Get top recommendations prioritizing restaurants and attractions."""
        # Score each route
        scored_routes = []
        for route in routes:
            score = 0

            # Prioritize closer airports slightly
            time_score = (self.MAX_FLIGHT_TIME_MINUTES - route['flight_time_min']) / 10
            score += time_score

            # Heavy bonus for restaurants
            if route['has_restaurants']:
                score += 10

            # Heavy bonus for attractions
            if route['has_attractions']:
                score += 10

            # Bonus for both
            if route['has_restaurants'] and route['has_attractions']:
                score += 5

            scored_routes.append((route, score))

        # Sort by score descending
        scored_routes.sort(key=lambda x: x[1], reverse=True)

        return [route for route, score in scored_routes[:count]]


def main():
    """Main application entry point."""
    planner = FlightPlanner()

    # Get all routes within 90 minutes
    routes = planner.get_routes_within_time()

    # Print summary
    planner.print_route_summary(routes)

    # Get top 5 recommendations
    top_routes = planner.get_top_recommendations(routes, count=5)

    print(f"\n{'='*80}")
    print("TOP 5 RECOMMENDED DESTINATIONS")
    print("(Prioritizing restaurants and attractions)")
    print(f"{'='*80}")

    for i, route in enumerate(top_routes, 1):
        print(f"\n--- RECOMMENDATION #{i} ---")
        planner.print_detailed_route(route)

    # Print all detailed routes
    print(f"\n{'='*80}")
    print("ALL DESTINATIONS - DETAILED VIEW")
    print(f"{'='*80}")

    for route in routes:
        planner.print_detailed_route(route)


if __name__ == '__main__':
    main()
