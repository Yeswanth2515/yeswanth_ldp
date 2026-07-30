import { useState } from "react";
import {
  Avatar,
  Box,
  Button,
  Checkbox,
  Divider,
  Slider,
  TextField,
  Typography,
  Stack
} from "@mui/material";

type TestingDemoProps = {
  onSubmit?: () => void;
};

const TestingDemo = ({ onSubmit }: TestingDemoProps) => {
  const [sliderValue, setSliderValue] = useState(50);
  const [checked, setChecked] = useState(true);
  const [name, setName] = useState("Yeswanth");
  const [showMessage, setShowMessage] = useState(false);

  return (
    <Box sx={{p:3}}>
      <Stack spacing={3}>
      <Typography variant="h4">
        React Testing Library Demo
      </Typography>

      <Typography variant="body1">
        Learn React Testing Library
      </Typography>

      <Button
        variant="contained"
        onClick={onSubmit}
      >
        Submit
      </Button>

      <Button disabled>
        Disabled Button
      </Button>

      <Checkbox
        checked={checked}
        onChange={(e) => setChecked(e.target.checked)}
      />

      <TextField
        label="Username"
        placeholder="Enter username"
        value={name}
        onChange={(e) => setName(e.target.value)}
      />

      <Avatar
        src="/avatar.png"
        alt="User Avatar"
      />

      <img
        src="/logo.png"
        alt="Company Logo"
        width={120}
      />
      </Stack>
      <Divider />

      <Slider
        value={sliderValue}
        min={0}
        max={100}
        onChange={(_, value) => setSliderValue(value as number)}
      />
    <Button
        onClick={() => {
        setTimeout(() => {
        setShowMessage(true);
        }, 2000);
    }}>
        Show Message
    </Button>

      {showMessage && (
        <Typography>
          Welcome to React Testing Library
        </Typography>
      )}
    </Box>
  );
};

export default TestingDemo;