export default function Footer() {
  return (
    <footer className="w-full border-t border-gray-800 bg-background/80 py-8 mt-auto">
      <div className="max-w-7xl mx-auto px-4 flex flex-col items-center justify-center gap-4">
        <div className="text-center">
          <span className="font-sans font-bold text-xl tracking-widest">
            <span className="text-white">RE:</span>
            <span className="text-primary">BOOT</span>
          </span>
        </div>
        <p className="text-gray-400 text-sm tracking-wide font-light">
          "Every circuit deserves a second chance."
        </p>
      </div>
    </footer>
  );
}
