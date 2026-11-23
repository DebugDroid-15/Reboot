import { Routes, Route } from 'react-router-dom';
import Landing from '../pages/Landing';
import Analysis from '../pages/Analysis';

export default function AppRouter() {
  return (
    <Routes>
      <Route path="/" element={<Landing />} />
      <Route path="/analysis" element={<Analysis />} />
    </Routes>
  );
}
