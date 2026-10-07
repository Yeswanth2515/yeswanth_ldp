import { Paper, Typography } from "@mui/material";

const Home = () => {
  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        Home
      </Typography>

      <Typography>
        You are on the Home page.
      </Typography>
    </Paper>
  );
};

export default Home;