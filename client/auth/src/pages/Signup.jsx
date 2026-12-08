
import { useState } from "react";
import { Link } from "react-router";
import "../css/auth.css";

function Signup() {
    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [confirmPassword, setConfirmPassword] = useState("");
    const [passwordError, setPasswordError] = useState(false);
    const [message, setMessage] = useState("");

    const handleSignup = async (e) => {
        e.preventDefault();
        setMessage("");

        if (password !== confirmPassword) {
            setPasswordError(true);
            return;
        }

        setPasswordError(false);

        try {
            const response = await fetch(
                "http://127.0.0.1:8000/api/auth/signup",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        name: name,
                        email: email,
                        password: password,
                        confirm_password: confirmPassword
                    })
                }
            );

            const data = await response.json();

            if (!response.ok) {
                setMessage(data.detail || "Signup failed!");
                return;
            }

            setMessage("Signup successful!");

            setName("");
            setEmail("");
            setPassword("");
            setConfirmPassword("");

        } catch (error) {
            setMessage("Unable to connect to server!");
        }
    };

    return (
        <div className="auth-container">
            <div className="auth-card">

                <h1>Create Account</h1>
                <p>Sign up to get started</p>

                <form onSubmit={handleSignup}>

                    <input
                        type="text"
                        placeholder="Full Name"
                        value={name}
                        onChange={(e) => setName(e.target.value)}
                        required
                    />

                    <input
                        type="email"
                        placeholder="Email Address"
                        value={email}
                        onChange={(e) => setEmail(e.target.value)}
                        required
                    />

                    <input
                        type="password"
                        placeholder="Password"
                        value={password}
                        onChange={(e) => {
                            setPassword(e.target.value);
                            setPasswordError(
                                confirmPassword !== "" &&
                                e.target.value !== confirmPassword
                            );
                        }}
                        required
                    />

                    <input
                        type="password"
                        placeholder="Confirm Password"
                        value={confirmPassword}
                        className={
                            passwordError ? "input-error" : ""
                        }
                        onChange={(e) => {
                            setConfirmPassword(e.target.value);
                            setPasswordError(
                                password !== e.target.value
                            );
                        }}
                        required
                    />

                    {passwordError && (
                        <p className="error-message">
                            Passwords do not match!
                        </p>
                    )}

                    <button type="submit">
                        Sign Up
                    </button>

                </form>

                {message && (
                    <p className="success-message">
                        {message}
                    </p>
                )}

                <p>
                    Already have an account?{" "}
                    <Link to="/login">Login</Link>
                </p>

            </div>
        </div>
    );
}

export default Signup;
