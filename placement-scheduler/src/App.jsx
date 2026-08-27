import { BrowserRouter, Routes, Route } from "react-router-dom";

import Dashboard from "./pages/Dashboard.jsx";
import Replanning from "./pages/Replanning.jsx";
import Schedule from "./pages/Schedule.jsx";

function App() {
  return (
    <BrowserRouter>
      <Routes>

        <Route
          path="/"
          element={<Dashboard />}
        />

        <Route
  path="/schedule"
  element={<Schedule />}
/>
        <Route
          path="/replanning"
          element={<Replanning />}
        />

      </Routes>
    </BrowserRouter>
  );
}

export default App;