import { createTheme } from "@mui/material/styles";

const theme = createTheme({
  palette: {
    mode: "dark",

    primary: {
      main: "#6C5DD3",
    },

    secondary: {
      main: "#A5A5A6",
    },

    background: {
      default: "#19181C",
      paper: "#201F24", 
    },

    grey: {
      900: "#262529",
    },

    text: {
      primary: "#FFFFFF",
      secondary: "#A5A5A6",
    },

    divider: "#413F4D",
  },

    typography: {
        fontFamily: '"Inter", sans-serif',
    },

  shape: {
    borderRadius: 16,
  },
});

export default theme;