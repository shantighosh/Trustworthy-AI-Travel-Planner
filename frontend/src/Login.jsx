
import { useState } from "react";
import "./Auth.css";

//const API_URL = "http://127.0.0.1:8000";
const API_URL = import.meta.env.VITE_API_URL;
function Login({ onLogin, onSwitchToRegister }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function handleLogin(event) {
    event.preventDefault();

    setLoading(true);
    setError("");

    try {
      const response = await fetch(`${API_URL}/api/auth/login`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          email: email,
          password: password
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Login failed");
      }

      // Send successful login details to App.jsx
      onLogin(data);

    } catch (err) {
      setError(
        err.message.includes("Failed to fetch")
          ? "Cannot connect to the server. Please check your backend."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="auth-page">

      <div className="auth-container">

        <div className="auth-left">
          <div className="auth-brand">
            ✈ TravelWise
          </div>

          <div className="auth-left-content">
            <span>EXPLORE INDIA WITH AI</span>

            <h1>
              Your next
              <br />
              journey begins
              <br />
              <span>here.</span>
            </h1>

            <p>
              Discover beautiful destinations,
              plan your trips and explore India
              with intelligent AI recommendations.
            </p>
          </div>

          <div className="auth-left-footer">
            Trustworthy AI Smart Travel Planner
          </div>
        </div>

        <div className="auth-right">

          <div className="auth-form-wrapper">

            <div className="auth-heading">
              <span>WELCOME BACK</span>
              <h2>Login to your account</h2>
              <p>
                Enter your details to continue your journey.
              </p>
            </div>

            <form onSubmit={handleLogin}>

              <div className="auth-input-group">
                <label>Email Address</label>

                <input
                  type="email"
                  placeholder="Enter your email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  required
                />
              </div>

              <div className="auth-input-group">
                <label>Password</label>

                <input
                  type="password"
                  placeholder="Enter your password"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  required
                />
              </div>

              {error && (
                <div className="auth-error">
                  {error}
                </div>
              )}

              <button
                type="submit"
                className="auth-submit-button"
                disabled={loading}
              >
                {loading ? "Logging in..." : "Login"}
              </button>

            </form>

            <div className="auth-switch">
              Don't have an account?

              <button
                type="button"
                onClick={onSwitchToRegister}
              >
                Create Account
              </button>
            </div>

          </div>

        </div>

      </div>

    </div>
  );
}

export default Login;
