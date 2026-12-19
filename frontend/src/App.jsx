
import { useState } from "react";
import "./App.css";

import Login from "./Login";
import Register from "./Register";
import MapView from "./MapView";

//const API_URL = "http://127.0.0.1:8000";
const API_URL = import.meta.env.VITE_API_URL;
const interestsList = [
  "beach",
  "adventure",
  "nature",
  "history",
  "culture",
  "wildlife",
  "mountains",
  "food"
];

function App() {

  // Authentication
  const [user, setUser] = useState(() => {
    try {
      const savedUser = localStorage.getItem("travelwiseUser");
      const savedToken = localStorage.getItem("travelwiseToken");

      return savedToken && savedUser ? JSON.parse(savedUser) : null;
    } catch {
      return null;
    }
  });

  const [page, setPage] = useState(() => {
    return localStorage.getItem("travelwiseToken") ? "home" : "login";
  });

  // Travel planner states
  const [budget, setBudget] = useState(15000);
  const [days, setDays] = useState(4);
  const [people, setPeople] = useState(2);
  const [month, setMonth] = useState(3);
  const [interests, setInterests] = useState(["beach", "adventure"]);
  const [topN, setTopN] = useState(5);

  // Recommendation states
  const [recommendations, setRecommendations] = useState([]);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  // Itinerary states
  const [itinerary, setItinerary] = useState(null);
  const [itineraryLoading, setItineraryLoading] = useState(false);
  const [itineraryError, setItineraryError] = useState("");

  const months = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
  ];

  // Handle successful login
  function handleLogin(data) {
    localStorage.setItem("travelwiseToken", data.access_token);
    localStorage.setItem("travelwiseUser", JSON.stringify(data.user));

    setUser(data.user);
    setPage("home");
  }

  // Handle logout
  function handleLogout() {
    localStorage.removeItem("travelwiseToken");
    localStorage.removeItem("travelwiseUser");

    setUser(null);
    setRecommendations([]);
    setMessage("");
    setError("");
    setItinerary(null);
    setItineraryError("");
    setPage("login");
  }

  // Handle registration
  function handleRegister() {
    setPage("login");
  }

  // Handle interests
  function handleInterest(interest) {
    if (interests.includes(interest)) {
      setInterests(interests.filter((item) => item !== interest));
    } else {
      setInterests([...interests, interest]);
    }
  }

  // Generate travel recommendations
  async function handleSubmit(event) {
    event.preventDefault();

    setLoading(true);
    setError("");
    setMessage("");
    setRecommendations([]);
    setItinerary(null);
    setItineraryError("");

    const requestData = {
      budget: Number(budget),
      days: Number(days),
      people: Number(people),
      interests: interests,
      month: Number(month),
      top_n: Number(topN)
    };

    try {
      const response = await fetch(
        `${API_URL}/api/recommendations`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(requestData)
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Recommendation request failed."
        );
      }

      setRecommendations(data.recommendations || []);
      setMessage(
        data.message || "Recommendations generated successfully."
      );

      setTimeout(() => {
        document.getElementById("results")?.scrollIntoView({
          behavior: "smooth"
        });
      }, 100);

    } catch (err) {
      setError(
        err.message.includes("Failed to fetch")
          ? "Cannot connect to backend. Please check whether FastAPI is running."
          : err.message
      );

    } finally {
      setLoading(false);
    }
  }

  // Generate itinerary for selected destination
  async function handleCreateItinerary(destination) {

    setItineraryLoading(true);
    setItinerary(null);
    setItineraryError("");

    const requestData = {
      destination: destination,
      days: Number(days),
      people: Number(people),
      budget: Number(budget)
    };

    try {
      const response = await fetch(
        `${API_URL}/api/itinerary`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json"
          },
          body: JSON.stringify(requestData)
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(
          data.detail || "Unable to generate itinerary."
        );
      }

      setItinerary(data);

      setTimeout(() => {
        document.getElementById("itinerary-section")?.scrollIntoView({
          behavior: "smooth"
        });
      }, 100);

    } catch (err) {
      setItineraryError(
        err.message.includes("Failed to fetch")
          ? "Cannot connect to backend. Please check whether FastAPI is running."
          : err.message
      );

    } finally {
      setItineraryLoading(false);
    }
  }

  // Format Indian currency
  function formatMoney(amount) {
    return Number(amount).toLocaleString("en-IN", {
      maximumFractionDigits: 0
    });
  }

  // Display login page
  if (page === "login") {
    return (
      <Login
        onLogin={handleLogin}
        onSwitchToRegister={() => setPage("register")}
      />
    );
  }

  // Display registration page
  if (page === "register") {
    return (
      <Register
        onRegister={handleRegister}
        onSwitchToLogin={() => setPage("login")}
      />
    );
  }

  // If no user is logged in, show login
  if (!user) {
    return (
      <Login
        onLogin={handleLogin}
        onSwitchToRegister={() => setPage("register")}
      />
    );
  }

  // TravelWise homepage after login
  return (
    <div className="app">

      {/* Navigation */}
      <nav className="navbar">

        <a href="#home" className="brand">
          <span className="brand-icon">✈</span>
          Travel<span>Wise</span>
        </a>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#planner">Plan Trip</a>
          <a href="#results">Recommendations</a>
          <a href="#itinerary-section">Itinerary</a>
          <a href="#about">About</a>
        </div>

        <div className="nav-user">
          <span>Hi, {user.name}</span>

          <button
            className="nav-button"
            onClick={handleLogout}
          >
            Logout
          </button>
        </div>

      </nav>

      {/* Hero section */}
      <header className="hero" id="home">

        <div className="hero-content">

          <span className="hero-tag">
            AI POWERED SMART TRAVEL PLANNER
          </span>

          <h1>
            Discover Your Next
            <span> Beautiful Journey.</span>
          </h1>

          <p>
            Explore beautiful destinations across India.
            Get intelligent travel recommendations based on
            your budget, interests, duration and weather.
          </p>

          <a href="#planner" className="hero-button">
            Plan Your Journey →
          </a>

          <div className="hero-features">
            <span>✓ Budget Friendly</span>
            <span>✓ AI Recommendations</span>
            <span>✓ Trustworthy AI</span>
          </div>

        </div>

        <div className="hero-image">
          <span>🌴</span>
          <h3>Explore India</h3>
          <p>Your journey starts here</p>
        </div>

      </header>

      {/* Travel planner */}
      <section className="planner-section" id="planner">

        <div className="section-heading">
          <span className="section-tag">PLAN YOUR JOURNEY</span>
          <h2>Find Your Perfect Destination</h2>
          <p>
            Enter your preferences and let our AI recommend
            suitable travel destinations.
          </p>
        </div>

        <form className="planner-card" onSubmit={handleSubmit}>

          <div className="form-grid">

            <div className="form-group">
              <label>Total Budget (₹)</label>
              <input
                type="number"
                min="1"
                value={budget}
                onChange={(e) => setBudget(e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>Travel Duration (Days)</label>
              <input
                type="number"
                min="1"
                max="30"
                value={days}
                onChange={(e) => setDays(e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>Number of Travellers</label>
              <input
                type="number"
                min="1"
                max="50"
                value={people}
                onChange={(e) => setPeople(e.target.value)}
                required
              />
            </div>

            <div className="form-group">
              <label>Travel Month</label>
              <select
                value={month}
                onChange={(e) => setMonth(e.target.value)}
              >
                {months.map((name, index) => (
                  <option key={name} value={index + 1}>
                    {name}
                  </option>
                ))}
              </select>
            </div>

          </div>

          <div className="form-group interests-group">
            <label>Select Your Interests</label>

            <div className="interest-list">
              {interestsList.map((interest) => (
                <label
                  key={interest}
                  className={`interest-option ${
                    interests.includes(interest) ? "selected" : ""
                  }`}
                >
                  <input
                    type="checkbox"
                    checked={interests.includes(interest)}
                    onChange={() => handleInterest(interest)}
                  />

                  {interest.charAt(0).toUpperCase() + interest.slice(1)}
                </label>
              ))}
            </div>
          </div>

          <div className="form-group top-n-group">
            <label>Number of Recommendations</label>

            <select
              value={topN}
              onChange={(e) => setTopN(e.target.value)}
            >
              <option value="3">3 Destinations</option>
              <option value="5">5 Destinations</option>
              <option value="10">10 Destinations</option>
            </select>
          </div>

          <button
            className="submit-button"
            type="submit"
            disabled={loading}
          >
            {loading
              ? "Finding Destinations..."
              : "✦ Find My Destinations"}
          </button>

        </form>

      </section>

      {/* Recommendation results */}
      <section className="results-section" id="results">

        <div className="section-heading">
          <span className="section-tag">AI RECOMMENDATIONS</span>
          <h2>Recommended Destinations</h2>
          <p>Explore destinations selected for your preferences.</p>
        </div>

        {loading && (
          <div className="status-message">
            Finding the best destinations for you...
          </div>
        )}

        {error && (
          <div className="error-message">
            <h3>Something went wrong</h3>
            <p>{error}</p>
          </div>
        )}

        {message && !error && (
          <div className="success-message">{message}</div>
        )}

        {recommendations.length > 0 && (
          <>

            {/* Recommendation cards */}
            <div className="recommendation-grid">

              {recommendations.map((place, index) => (
                <div className="destination-card" key={index}>

                  <div className="destination-number">
                    DESTINATION {index + 1}
                  </div>

                  <div className="destination-content">

                    <span className="destination-category">
                      {place.category}
                    </span>

                    <h3>{place.destination}</h3>
                    <p>📍 {place.state}</p>

                    <div className="destination-details">

                      <div>
                        <small>Estimated Budget</small>
                        <strong>
                          ₹{formatMoney(place.estimated_budget)}
                        </strong>
                      </div>

                      <div>
                        <small>Rating</small>
                        <strong>⭐ {place.rating}</strong>
                      </div>

                      <div>
                        <small>Visit Duration</small>
                        <strong>{place.visit_duration_hours} hours</strong>
                      </div>

                    </div>

                    <div className="score-section">

                      <div className="score-heading">
                        <span>Recommendation Score</span>
                        <strong>{place.destination_score}</strong>
                      </div>

                      <div className="score-track">
                        <div
                          className="score-fill"
                          style={{
                            width: `${Math.min(
                              100,
                              Math.max(0, Number(place.destination_score))
                            )}%`
                          }}
                        ></div>
                      </div>

                    </div>

                    <div className="weather-details">
                      <span>Weather: {place.weather_score}</span>
                      <span>Rain Risk: {place.rain_risk_score}</span>
                    </div>

                    {/* Create Itinerary Button */}
                    <button
                      className="submit-button"
                      type="button"
                      onClick={() => handleCreateItinerary(place.destination)}
                      disabled={itineraryLoading}
                    >
                      {itineraryLoading
                        ? "Creating Itinerary..."
                        : "🗓 Create Itinerary"}
                    </button>

                  </div>
                </div>
              ))}

            </div>

            {/* Destination Map */}
            <div className="map-section">

              <div className="section-heading">
                <span className="section-tag">
                  DESTINATION LOCATIONS
                </span>

                <h2>Explore Destinations on Map</h2>

                <p>
                  View the geographical locations of your recommended
                  destinations. Click on a marker to see destination details.
                </p>
              </div>

              <MapView recommendations={recommendations} />

            </div>

          </>
        )}

        {!loading && !error && !message && (
          <div className="empty-results">
            <span>🧭</span>
            <h3>Your journey begins here!</h3>
            <p>Submit your travel preferences to see recommendations.</p>
          </div>
        )}

        {!loading && message && recommendations.length === 0 && !error && (
          <div className="empty-results">
            <h3>No matching destinations found.</h3>
            <p>Try changing your budget or travel preferences.</p>
          </div>
        )}

      </section>

      {/* Itinerary Section */}
      <section className="results-section" id="itinerary-section">

        <div className="section-heading">
          <span className="section-tag">YOUR TRAVEL PLAN</span>
          <h2>Day-Wise Travel Itinerary</h2>
          <p>
            Generate a travel schedule for your selected destination
            and nearby attractions.
          </p>
        </div>

        {itineraryLoading && (
          <div className="status-message">
            Creating your day-wise itinerary...
          </div>
        )}

        {itineraryError && (
          <div className="error-message">
            <h3>Itinerary generation failed</h3>
            <p>{itineraryError}</p>
          </div>
        )}

        {itinerary && (
          <div className="itinerary-container">

            <div className="success-message">
              {itinerary.message}
            </div>

            <h3>
              Your trip to {itinerary.destination}
            </h3>

            <p>
              Planned duration: {itinerary.total_days} days
            </p>

            {itinerary.itinerary.length === 0 && (
              <p>
                No suitable nearby attractions were found for this itinerary.
              </p>
            )}

            <div className="itinerary-grid">

              {itinerary.itinerary.map((dayPlan) => (
                <div className="destination-card" key={dayPlan.day}>

                  <div className="destination-number">
                    DAY {dayPlan.day}
                  </div>

                  <div className="destination-content">

                    <h3>Places to Visit</h3>

                    {dayPlan.places.map((place, index) => (
                      <div
                        className="itinerary-place"
                        key={`${place.place}-${index}`}
                      >

                        <h4>{index + 1}. {place.place}</h4>

                        <p>📍 {place.state}</p>

                        <p>
                          Visit Duration: {place.duration_hours} hours
                        </p>

                        <p>
                          Distance from selected destination:{" "}
                          {place.distance_km} km
                        </p>

                      </div>
                    ))}

                  </div>

                </div>
              ))}

            </div>

            <p className="itinerary-note">
              Note: Distances are approximate straight-line distances.
              Travel time, road routes and actual expenses are not yet included.
            </p>

          </div>
        )}

      </section>

      {/* About section */}
      <section className="about-section" id="about">

        <div className="section-heading">
          <span className="section-tag">ABOUT OUR PROJECT</span>
          <h2>Travel Planning with Trustworthy AI</h2>
          <p>
            Our system uses machine learning to provide
            intelligent and understandable travel recommendations.
          </p>
        </div>

        <div className="trust-grid">

          <div className="trust-card">
            <span>🤖</span>
            <h3>AI Recommendations</h3>
            <p>Machine learning-based destination recommendations.</p>
          </div>

          <div className="trust-card">
            <span>🔍</span>
            <h3>Explainable AI</h3>
            <p>SHAP helps explain the model predictions.</p>
          </div>

          <div className="trust-card">
            <span>🛡️</span>
            <h3>Trust Validation</h3>
            <p>Data quality and recommendation validation.</p>
          </div>

          <div className="trust-card">
            <span>⚖️</span>
            <h3>Fairness Analysis</h3>
            <p>Analysis of recommendations across states and categories.</p>
          </div>

        </div>

      </section>

      {/* Footer */}
      <footer className="footer">
        <h2>✈ TravelWise</h2>
        <p>
          Trustworthy AI-Based Smart Travel Planner and
          Itinerary Recommendation System
        </p>
        <small>Academic Project | 2026</small>
      </footer>

    </div>
  );
}

export default App;
