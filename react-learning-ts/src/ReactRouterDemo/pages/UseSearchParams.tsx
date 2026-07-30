import {
  Button,
  Paper,
  Stack,
  Typography,
} from "@mui/material";
import { useSearchParams } from "react-router-dom";

const UseSearchParams = () => {
  const [searchParams, setSearchParams] = useSearchParams();

  const page = searchParams.get("page");
  const sort = searchParams.get("sort");

  return (
    <Paper sx={{ p: 4 }}>
      <Typography variant="h4" gutterBottom>
        useSearchParams Demo
      </Typography>

      <Typography sx={{mb:2}}>
        <strong>Page:</strong> {page || "Not Selected"}
      </Typography>

      <Typography sx={{mb:4}}>
        <strong>Sort:</strong> {sort || "Not Selected"}
      </Typography>

      <Typography variant="h6" gutterBottom>
        Change Page
      </Typography>

      <Stack direction="row" spacing={2} sx={{mb:4}}>
        <Button
          variant="contained"
          onClick={() =>
            setSearchParams({
              page: "1",
            })
          }
        >
          Page 1
        </Button>

        <Button
          variant="contained"
          onClick={() =>
            setSearchParams({
              page: "2",
            })
          }
        >
          Page 2
        </Button>

        <Button
          variant="contained"
          onClick={() =>
            setSearchParams({
              page: "3",
            })
          }
        >
          Page 3
        </Button>
      </Stack>

      <Typography variant="h6" gutterBottom>
        Change Sort
      </Typography>

      <Stack direction="row" spacing={2}>
        <Button
          variant="contained"
          onClick={() =>
            setSearchParams({
              sort: "name",
            })
          }
        >
          Name
        </Button>

        <Button
          variant="contained"
          onClick={() =>
            setSearchParams({
              sort: "price",
            })
          }
        >
          Price
        </Button>
      </Stack>
    </Paper>
  );
};

export default UseSearchParams;