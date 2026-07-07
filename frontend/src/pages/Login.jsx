import { useState } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";

function Login() {
  const navigate = useNavigate();

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  const handleLogin = async (e) => {
    e.preventDefault();

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/api/token/",
        {
          username,
          password,
        }
      );

      localStorage.setItem("access", response.data.access);
      localStorage.setItem("refresh", response.data.refresh);

      navigate("/dashboard");
    } catch (error) {
      console.error(error);

      alert("Login Failed!");
    }
  };

  return (
    <div className="container mt-5">

      <h1 className="text-center mb-4">
        CodeGuardianAI
      </h1>

      <form
        onSubmit={handleLogin}
        className="card p-4 shadow"
      >

        <div className="mb-3">

          <label className="form-label">
            Username
          </label>

          <input
            type="text"
            className="form-control"
            placeholder="Enter your username"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            required
          />

        </div>

        <div className="mb-3">

          <label className="form-label">
            Password
          </label>

          <input
            type="password"
            className="form-control"
            placeholder="Enter your password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />

        </div>

        <button
          type="submit"
          className="btn btn-primary w-100"
        >
          Login
        </button>

      </form>

    </div>
  );
}

export default Login;