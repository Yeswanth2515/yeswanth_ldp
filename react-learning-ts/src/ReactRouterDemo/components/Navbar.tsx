import { AppBar, Toolbar, Typography, Stack } from "@mui/material";
import { NavLink } from "react-router-dom";

const Navbar = () => {
  const getNavStyle = ({ isActive }: { isActive: boolean }) => ({
    textDecoration: "none",
    color: isActive ? "#FFD54F" : "white",
    borderBottom: isActive ? "2px solid #FFD54F" : "none",
    paddingBottom: "4px",
    fontWeight: isActive ? 700 : 500,
  });

  return (
    <AppBar position="static">
      <Toolbar
        sx={{
          display: "flex",
          justifyContent: "space-between",
        }}
      >
        <Typography variant="h6">
          React Router Demo
        </Typography>

        <Stack direction="row" spacing={3}>
          <NavLink to="/" end style={getNavStyle}>
            Home
          </NavLink>

          <NavLink to="/link" style={getNavStyle}>
            Link
          </NavLink>

          <NavLink to="/use-navigate" style={getNavStyle}>
            useNavigate
          </NavLink>

          <NavLink to="/use-location" style={getNavStyle}>
            useLocation
          </NavLink>

          <NavLink to="/use-params" style={getNavStyle}>
            useParams
          </NavLink>
        
          {/* <NavLink to="/use-search-params" style={getNavStyle}>
            useSearchParams
          </NavLink> */}

          <NavLink to="/nested" style={getNavStyle}>
            Nested Routes
          </NavLink>

        </Stack>
      </Toolbar>
    </AppBar>
  );
};

export default Navbar;