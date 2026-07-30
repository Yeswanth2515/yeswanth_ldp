import { lazy, Suspense } from "react";
import { BrowserRouter, Routes, Route } from "react-router-dom";

import DemoLayout from "./layouts/DemoLayout";

// Lazy Loaded Pages
const Home = lazy(() => import("./pages/Home"));
const LinkDemo = lazy(() => import("./pages/Link"));
const UseNavigate = lazy(() => import("./pages/UseNavigate"));
const UseLocation = lazy(() => import("./pages/UseLocation"));
const UseParams = lazy(() => import("./pages/UseParams"));
const UseSearchParams = lazy(() => import("./pages/UseSearchParams"));
const NestedRoutes = lazy(() => import("./pages/NestedRoutes"));
const Overview = lazy(() => import("./pages/Overview"));
const Profile = lazy(() => import("./pages/Profile"));
const Settings = lazy(() => import("./pages/Settings"));
const ContractDetails = lazy(() => import("./pages/ContractDetails"));
const NotFound = lazy(() => import("./pages/NotFound"));

const ReactRouterDemo = () => {
  return (
    <BrowserRouter>
      <Suspense fallback={<h2>Loading...</h2>}>
        <Routes>
          <Route path="/" element={<DemoLayout />}>
            <Route index element={<Home />} />

            <Route path="link" element={<LinkDemo />} />

            <Route path="use-navigate" element={<UseNavigate />} />

            <Route path="use-location" element={<UseLocation />} />

            <Route path="use-params" element={<UseParams />} />

            <Route
              path="contract/:id"
              element={<ContractDetails />}
            />

            <Route
              path="use-search-params"
              element={<UseSearchParams />}
            />

            <Route path="nested" element={<NestedRoutes />}>
              <Route index element={<Overview />} />
              <Route path="profile" element={<Profile />} />
              <Route path="settings" element={<Settings />} />
            </Route>

            <Route path="*" element={<NotFound />} />
          </Route>
        </Routes>
      </Suspense>
    </BrowserRouter>
  );
};

export default ReactRouterDemo;