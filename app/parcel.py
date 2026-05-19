"""
Parcel Delivery Tracking System
================================

Description:
------------
This Python example demonstrates how a parcel delivery application can:
1. Store parcel information
2. Track courier GPS coordinates
3. Calculate distance to destination
4. Update parcel delivery status
5. Estimate delivery progress
6. Simulate real-time parcel tracking

Technologies Used:
------------------
- Python 3
- math module (Haversine distance)
- datetime module
- dataclasses
- typing

This example is suitable for:
-----------------------------
- Logistics systems
- Courier tracking applications
- Delivery management systems
- Academic projects
- Backend API prototypes

Author:
-------
Example implementation for learning and development.
"""

from dataclasses import dataclass, field
from datetime import datetime
from math import radians, cos, sin, asin, sqrt
from typing import List, Tuple


# ============================================================
# HELPER FUNCTION
# ============================================================

def haversine_distance(lat1, lon1, lat2, lon2):
    """
    Calculate the great-circle distance between two GPS coordinates.

    Parameters:
    -----------
    lat1, lon1 : float
        Latitude and longitude of first location

    lat2, lon2 : float
        Latitude and longitude of second location

    Returns:
    --------
    float
        Distance in kilometers
    """

    # Radius of Earth in kilometers
    EARTH_RADIUS = 6371

    # Convert degrees to radians
    lat1, lon1, lat2, lon2 = map(
        radians,
        [lat1, lon1, lat2, lon2]
    )

    # Haversine formula
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    c = 2 * asin(sqrt(a))

    return EARTH_RADIUS * c


# ============================================================
# DATA MODELS
# ============================================================

@dataclass
class Location:
    """
    Represents a geographical location.
    """

    latitude: float
    longitude: float
    address: str


@dataclass
class TrackingUpdate:
    """
    Stores a tracking event for the parcel.
    """

    timestamp: datetime
    latitude: float
    longitude: float
    status: str


@dataclass
class Parcel:
    """
    Represents a parcel in the delivery system.
    """

    tracking_number: str
    sender_name: str
    receiver_name: str
    destination: Location

    current_latitude: float
    current_longitude: float

    status: str = "Pending"

    tracking_history: List[TrackingUpdate] = field(default_factory=list)

    # --------------------------------------------------------
    # Update parcel location
    # --------------------------------------------------------
    def update_location(self, latitude, longitude, status):
        """
        Update the parcel GPS location and status.

        Parameters:
        -----------
        latitude : float
            Current GPS latitude

        longitude : float
            Current GPS longitude

        status : str
            Current delivery status
        """

        self.current_latitude = latitude
        self.current_longitude = longitude
        self.status = status

        # Add tracking history entry
        self.tracking_history.append(
            TrackingUpdate(
                timestamp=datetime.now(),
                latitude=latitude,
                longitude=longitude,
                status=status
            )
        )

    # --------------------------------------------------------
    # Calculate distance to destination
    # --------------------------------------------------------
    def distance_to_destination(self):
        """
        Calculate current distance between parcel
        and destination.

        Returns:
        --------
        float
            Distance in kilometers
        """

        return haversine_distance(
            self.current_latitude,
            self.current_longitude,
            self.destination.latitude,
            self.destination.longitude
        )

    # --------------------------------------------------------
    # Check if parcel delivered
    # --------------------------------------------------------
    def is_delivered(self):
        """
        Determine whether parcel has reached destination.

        Returns:
        --------
        bool
        """

        return self.status.lower() == "delivered"

    # --------------------------------------------------------
    # Display parcel details
    # --------------------------------------------------------
    def display_tracking_info(self):
        """
        Print parcel tracking information.
        """

        print("\n===================================")
        print(" PARCEL TRACKING INFORMATION")
        print("===================================")

        print(f"Tracking Number : {self.tracking_number}")
        print(f"Sender          : {self.sender_name}")
        print(f"Receiver        : {self.receiver_name}")
        print(f"Status          : {self.status}")

        print("\nDestination:")
        print(f"Address         : {self.destination.address}")
        print(f"Latitude        : {self.destination.latitude}")
        print(f"Longitude       : {self.destination.longitude}")

        print("\nCurrent Location:")
        print(f"Latitude        : {self.current_latitude}")
        print(f"Longitude       : {self.current_longitude}")

        distance = self.distance_to_destination()

        print(f"\nDistance Remaining: {distance:.2f} km")

        print("\n===================================\n")

    # --------------------------------------------------------
    # Display full tracking history
    # --------------------------------------------------------
    def show_tracking_history(self):
        """
        Print all parcel tracking updates.
        """

        print("\nTRACKING HISTORY")
        print("==============================")

        for update in self.tracking_history:
            print(
                f"{update.timestamp} | "
                f"{update.status} | "
                f"Lat: {update.latitude}, "
                f"Lon: {update.longitude}"
            )


# ============================================================
# DELIVERY SIMULATION
# ============================================================

def simulate_delivery(parcel: Parcel,
                      route_coordinates: List[Tuple[float, float]]):
    """
    Simulate parcel movement along a route.

    Parameters:
    -----------
    parcel : Parcel
        Parcel object

    route_coordinates : list
        List of GPS coordinates
    """

    print("\nStarting Delivery Simulation...\n")

    for index, (lat, lon) in enumerate(route_coordinates):

        # Determine delivery status
        if index == 0:
            status = "Collected"
        elif index < len(route_coordinates) - 1:
            status = "In Transit"
        else:
            status = "Delivered"

        # Update parcel location
        parcel.update_location(lat, lon, status)

        # Display current tracking information
        parcel.display_tracking_info()

    print("Delivery Completed Successfully.\n")


# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    # --------------------------------------------------------
    # Define destination location
    # Example coordinates:
    # Cape Town city center
    # --------------------------------------------------------

    destination = Location(
        latitude=-33.9249,
        longitude=18.4241,
        address="Cape Town City Centre, South Africa"
    )

    # --------------------------------------------------------
    # Create parcel object
    # --------------------------------------------------------

    parcel = Parcel(
        tracking_number="PKG20260513001",
        sender_name="Online Store Ltd",
        receiver_name="John Doe",

        destination=destination,

        current_latitude=-34.0000,
        current_longitude=18.3000
    )

    # --------------------------------------------------------
    # Example GPS route coordinates
    # Simulating courier movement
    # --------------------------------------------------------

    route = [
        (-34.0000, 18.3000),
        (-33.9800, 18.3400),
        (-33.9600, 18.3700),
        (-33.9400, 18.4000),
        (-33.9249, 18.4241)
    ]

    # --------------------------------------------------------
    # Start simulation
    # --------------------------------------------------------

    simulate_delivery(parcel, route)

    # --------------------------------------------------------
    # Show tracking history
    # --------------------------------------------------------

    parcel.show_tracking_history()