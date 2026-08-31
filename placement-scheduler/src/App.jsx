import { BrowserRouter, Routes, Route } from "react-router-dom";

import Dashboard from "./pages/Dashboard.jsx";
import Replanning from "./pages/Replanning.jsx";
import Schedule from "./pages/Schedule.jsx";
import Companies from "./pages/Companies";
import Students from "./pages/Students";
import Rooms from "./pages/Rooms";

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
<Route path="/companies" element={<Companies />} />
<Route path="/students" element={<Students />} />
<Route path="/rooms" element={<Rooms />} />
        <Route
          path="/replanning"
          element={<Replanning />}
        />

      </Routes>
    </BrowserRouter>
  );
}

export default App;