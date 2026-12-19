
import { useState } from "react";
import "./Auth.css";

//const API_URL = "http://127.0.0.1:8000";
const API_URL = import.meta.env.VITE_API_URL;
function Register({ onRegister, onSwitchToLogin }) {
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  async function handleRegister(event) {
    event.preventDefault();

    setError("");
    setSuccess("");

    if (password.length < 8) {
      setError("Password must contain at least 8 characters.");
      return;
    }

    if (password !== confirmPassword) {
      setError("Passwords do not match.");
      return;
    }

    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/api/auth/register`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          name: name,
          email: email,
          password: password
        })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Registration failed.");
      }

      setSuccess("Account created successfully! You can now log in.");

      setTimeout(() => {
        onRegister(email);
      }, 1200);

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
            <span>START YOUR ADVENTURE</span>

            <h1>
              Discover
              <br />
              new places.
              <br />
              <span>Create memories.</span>
            </h1>

            <p>
              Create your account and explore
              amazing destinations across India
              with our intelligent travel planner.
            </p>
          </div>

          <div className="auth-left-footer">
            Your journey starts here.
          </div>
        </div>

        <div className="auth-right">

          <div className="auth-form-wrapper">

            <div className="auth-heading">
              <span>JOIN TRAVELWISE</span>
              <h2>Create your account</h2>
              <p>
                Enter your details to get started.
              </p>
            </div>

            <form onSubmit={handleRegister}>

              <div className="auth-input-group">
                <label>Full Name</label>

                <input
                  type="text"
                  placeholder="Enter your name"
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  required
                />
              </div>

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
                  placeholder="Minimum 8 characters"
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  minLength={8}
                  required
                />
              </div>

              <div className="auth-input-group">
                <label>Confirm Password</label>

                <input
                  type="password"
                  placeholder="Enter password again"
                  value={confirmPassword}
                  onChange={(e) => setConfirmPassword(e.target.value)}
                  minLength={8}
                  required
                />
              </div>

              {error && (
                <div className="auth-error">
                  {error}
                </div>
              )}

              {success && (
                <div className="auth-success">
                  {success}
                </div>
              )}

              <button
                type="submit"
                className="auth-submit-button"
                disabled={loading}
              >
                {loading ? "Creating Account..." : "Create Account"}
              </button>

            </form>

            <div className="auth-switch">
              Already have an account?

              <button
                type="button"
                onClick={onSwitchToLogin}
              >
                Login
              </button>
            </div>

          </div>

        </div>

      </div>

    </div>
  );
}

export default Register;
