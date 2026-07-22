import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import { AuthProvider, useAuth } from './context/AuthContext';
import { DataProvider } from './context/DataContext';
import AppLayout from './components/Layout/AppLayout';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import DigitalTwin from './pages/DigitalTwin';
import AICommandCenter from './pages/AICommandCenter';
import IncidentCenter from './pages/IncidentCenter';
import ComplianceCenter from './pages/ComplianceCenter';
import MaintenanceCenter from './pages/MaintenanceCenter';
import AnalyticsCenter from './pages/AnalyticsCenter';

function ProtectedRoute({ children }) {
  const { isAuthenticated } = useAuth();
  return isAuthenticated ? children : <Navigate to="/login" replace />;
}

function AppRoutes() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/" element={
        <ProtectedRoute>
          <DataProvider>
            <AppLayout />
          </DataProvider>
        </ProtectedRoute>
      }>
        <Route index element={<Navigate to="/dashboard" replace />} />
        <Route path="dashboard" element={<Dashboard />} />
        <Route path="digital-twin" element={<DigitalTwin />} />
        <Route path="ai-command" element={<AICommandCenter />} />
        <Route path="incidents" element={<IncidentCenter />} />
        <Route path="compliance" element={<ComplianceCenter />} />
        <Route path="maintenance" element={<MaintenanceCenter />} />
        <Route path="analytics" element={<AnalyticsCenter />} />
      </Route>
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </BrowserRouter>
  );
}
