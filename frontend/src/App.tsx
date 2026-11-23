import { BrowserRouter } from 'react-router-dom';
import AppRouter from './routes/AppRouter';
import { DemoProvider } from './demo/DemoController';

function App() {
  return (
    <DemoProvider>
      <BrowserRouter>
        <AppRouter />
      </BrowserRouter>
    </DemoProvider>
  );
}

export default App;
