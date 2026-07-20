import { useState } from "react";

import Box from "@mui/material/Box";
import Button from "@mui/material/Button";
import Checkbox from "@mui/material/Checkbox";
import Container from "@mui/material/Container";
import Divider from "@mui/material/Divider";
import FormControlLabel from "@mui/material/FormControlLabel";
import IconButton from "@mui/material/IconButton";
import InputAdornment from "@mui/material/InputAdornment";
import Link from "@mui/material/Link";
import Paper from "@mui/material/Paper";
import Stack from "@mui/material/Stack";
import TextField from "@mui/material/TextField";
import Typography from "@mui/material/Typography";

import LoginIcon from "@mui/icons-material/Login";
import EmailIcon from "@mui/icons-material/Email";
import LockIcon from "@mui/icons-material/Lock";
import Visibility from "@mui/icons-material/Visibility";
import VisibilityOff from "@mui/icons-material/VisibilityOff";

function LoginMui() {
  const [showPassword, setShowPassword] = useState(false);
  return (
    <Container maxWidth="sm">
      <Box
        sx={{
          minHeight: "100vh",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        <Paper
          sx={(theme) => ({
            width: "100%",
            maxWidth: 420,
            // borderRadius: theme.shape.borderRadius,
            p: theme.spacing(4),
          })}
        >
          <Stack spacing={1}>
            <Typography
              variant="h4"
              align="center"
              color="primary"
            >
              Welcome Back
            </Typography>

            <Typography
              variant="body2"
              align="center"
              color="text.secondary"
            >
              Login to continue
            </Typography>

            <Divider />
            <TextField
              label="Email"
              placeholder="Enter your email"
              slotProps={{
                input: {
                  startAdornment: (
                    <InputAdornment position="start">
                      <EmailIcon color="primary" />
                    </InputAdornment>
                  ),
                },
              }}
            />
            <TextField
              label="Password"
              type={showPassword ? "text" : "password"}
              placeholder="Enter your password"
              slotProps={{
                input: {
                  startAdornment: (
                    <InputAdornment position="start">
                      <LockIcon color="primary" />
                    </InputAdornment>
                  ),

                  endAdornment: (
                    <InputAdornment position="end">
                      <IconButton
                        onClick={() =>
                          setShowPassword(!showPassword)
                        }
                      >
                        {showPassword ? (
                          <VisibilityOff />
                        ) : (
                          <Visibility />
                        )}
                      </IconButton>
                    </InputAdornment>
                  ),
                },
              }}
            />
            <FormControlLabel
              control={<Checkbox color="primary" />}
              label="Remember Me"
            />
            <Button
              startIcon={<LoginIcon />}
              size="large"
            >
              Login
            </Button>
            <Link
              href="#"
              underline="hover"
              align="center"
            >
              Forgot Password?
            </Link>

            <Divider>
              <Typography variant="body2">
                OR
              </Typography>
            </Divider>
            <Typography
              variant="body2"
              align="center"
            >
              Don't have an account?
              <Link
                href="#"
                underline="hover"
              >
                Sign Up
              </Link>
            </Typography>
          </Stack>
        </Paper>
      </Box>
    </Container>
  );
}

export default LoginMui;