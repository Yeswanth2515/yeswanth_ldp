import { Outlet } from "react-router-dom";
import { Box } from "@mui/material";

import Navbar from "../components/Navbar";

const DemoLayout = () => {
  return (
    <>
      <Navbar />

      <Box sx={{p:4}}>
        <Outlet />
      </Box>
    </>
  );
};

export default DemoLayout;