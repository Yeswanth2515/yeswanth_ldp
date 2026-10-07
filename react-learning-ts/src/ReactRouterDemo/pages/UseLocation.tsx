import { Paper, Typography } from "@mui/material";
import { useLocation } from "react-router-dom";

const UseLocation = () => {
  const location = useLocation();

  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        useLocation Demo
      </Typography>

      <Typography>
        <strong>Pathname:</strong> {location.pathname}
      </Typography>

      <Typography>
        <strong>Search:</strong> {location.search || "None"}
      </Typography>

      <Typography>
        <strong>Hash:</strong> {location.hash || "None"}
      </Typography>

      <Typography>
        <strong>State:</strong>{" "}
        {location.state ? JSON.stringify(location.state) : "None"}
      </Typography>
    </Paper>
  );
};

export default UseLocation;