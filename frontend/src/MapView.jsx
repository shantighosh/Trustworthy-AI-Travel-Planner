
import {
  MapContainer,
  TileLayer,
  CircleMarker,
  Popup
} from "react-leaflet";

import "leaflet/dist/leaflet.css";

function MapView({ recommendations }) {

  if (!recommendations || recommendations.length === 0) {
    return null;
  }

  return (
    <div className="map-container">

      <MapContainer
        center={[22.5, 82.5]}
        zoom={4}
        scrollWheelZoom={true}
        style={{
          height: "450px",
          width: "100%",
          borderRadius: "15px"
        }}
      >

        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />

        {recommendations.map((place, index) => (

          <CircleMarker
            key={index}
            center={[
              Number(place.latitude),
              Number(place.longitude)
            ]}
            radius={9}
            pathOptions={{
              color: "#ffffff",
              fillColor: "#2563eb",
              fillOpacity: 0.9,
              weight: 2
            }}
          >

            <Popup>
              <div>
                <h3>{place.destination}</h3>
                <p>{place.state}</p>
                <p>Category: {place.category}</p>
                <p>
                  Recommendation Score: {place.destination_score}
                </p>
              </div>
            </Popup>

          </CircleMarker>

        ))}

      </MapContainer>

    </div>
  );
}

export default MapView;
