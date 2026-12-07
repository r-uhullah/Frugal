import SearchBar from './searchBar.jsx'
import Footer from './footer.jsx'

function App() {
  return (
    <div className="h-screen overflow-hidden flex flex-col justify-between">
      <main className="flex-1 flex items-center justify-center">
        <SearchBar />
      </main>

      <Footer />
    </div>
  );
}


export default App