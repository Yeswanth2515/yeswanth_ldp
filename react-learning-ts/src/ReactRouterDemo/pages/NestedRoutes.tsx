import { Button, Paper, Stack, Typography } from "@mui/material";
import { Link, Outlet } from "react-router-dom";

const NestedRoutes = () => {
  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        Nested Routes Demo
      </Typography>

      <Typography sx={{mb:3}}>
        Select any nested route.
      </Typography>

      <Stack direction="row" spacing={2} sx={{mb:4}}>
        <Button
          component={Link}
          to="/nested"
          variant="contained"
        >
          Overview
        </Button>

        <Button
          component={Link}
          to="/nested/profile"
          variant="contained"
        >
          Profile
        </Button>

        <Button
          component={Link}
          to="/nested/settings"
          variant="contained"
        >
          Settings
        </Button>
      </Stack>

      <Outlet />
    </Paper>
  );
};

export default NestedRoutes;