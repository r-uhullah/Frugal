import { Search } from 'lucide-react';

export default function SearchBar() {
  return (
    <div className="flex flex-col items-center gap-6">
      <img
        className="w-120 object-contain rounded-xl"
        src="/logo.png"
        alt="Frudal Logo"
      />
      <div className="flex items-center gap-3">
        <input
          className="bg-gray-300 rounded-xl py-3 px-5 w-80 sm:w-96"
          placeholder="What are you looking for?"
        />
        <button className="bg-blue-500 p-3 rounded hover:bg-blue-600 cursor-pointer active:scale-95 transition text-white">
          <Search />
        </button>
      </div>
    </div>
  );
}
