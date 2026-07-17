import { useNavigate } from 'react-router-dom';
import { LogOut, LayoutDashboard, Users, Briefcase, Settings } from 'lucide-react';

export default function Dashboard() {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem('opspilot_token');
    navigate('/login');
  };

  return (
    <div className="min-h-screen bg-slate-50 flex">
      {/* Sidebar Navigation */}
      <aside className="w-64 bg-white border-r border-slate-200 hidden md:flex flex-col">
        <div className="h-16 flex items-center px-6 border-b border-slate-200">
          <h1 className="text-xl font-bold text-blue-600">OpsPilot</h1>
        </div>
        
        <nav className="flex-1 px-4 py-6 space-y-2">
          <a href="#" className="flex items-center px-3 py-2.5 bg-blue-50 text-blue-700 rounded-xl font-medium transition-colors">
            <LayoutDashboard size={20} className="mr-3" />
            Dashboard
          </a>
          <a href="#" className="flex items-center px-3 py-2.5 text-slate-600 hover:bg-slate-100 rounded-xl font-medium transition-colors">
            <Briefcase size={20} className="mr-3" />
            Jobs
          </a>
          <a href="#" className="flex items-center px-3 py-2.5 text-slate-600 hover:bg-slate-100 rounded-xl font-medium transition-colors">
            <Users size={20} className="mr-3" />
            Customers
          </a>
          <a href="#" className="flex items-center px-3 py-2.5 text-slate-600 hover:bg-slate-100 rounded-xl font-medium transition-colors">
            <Settings size={20} className="mr-3" />
            Settings
          </a>
        </nav>

        <div className="p-4 border-t border-slate-200">
          <button
            onClick={handleLogout}
            className="flex items-center justify-center w-full px-4 py-2 text-sm font-medium text-red-600 bg-red-50 hover:bg-red-100 rounded-lg transition-colors"
          >
            <LogOut size={16} className="mr-2" />
            Sign Out
          </button>
        </div>
      </aside>

      {/* Main Content Area */}
      <main className="flex-1 flex flex-col h-screen overflow-hidden">
        {/* Header */}
        <header className="h-16 bg-white border-b border-slate-200 flex items-center justify-between px-8 shadow-sm z-10">
          <h2 className="text-xl font-semibold text-slate-800">Overview</h2>
          <div className="flex items-center space-x-4">
            <div className="w-8 h-8 bg-blue-100 rounded-full flex items-center justify-center text-blue-700 font-bold">
              OP
            </div>
          </div>
        </header>

        {/* Dashboard Content */}
        <div className="flex-1 overflow-auto p-8">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:shadow-md transition-shadow">
              <h3 className="text-sm font-medium text-slate-500 mb-1">Active Jobs</h3>
              <p className="text-3xl font-bold text-slate-800">12</p>
            </div>
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:shadow-md transition-shadow">
              <h3 className="text-sm font-medium text-slate-500 mb-1">Pending Invoices</h3>
              <p className="text-3xl font-bold text-slate-800">4</p>
            </div>
            <div className="bg-white p-6 rounded-2xl shadow-sm border border-slate-100 hover:shadow-md transition-shadow">
              <h3 className="text-sm font-medium text-slate-500 mb-1">Total Customers</h3>
              <p className="text-3xl font-bold text-slate-800">48</p>
            </div>
          </div>

          <div className="bg-white rounded-2xl shadow-sm border border-slate-100 p-8 text-center h-64 flex flex-col items-center justify-center">
            <div className="w-16 h-16 bg-slate-100 rounded-full flex items-center justify-center mb-4">
              <Briefcase size={24} className="text-slate-400" />
            </div>
            <h3 className="text-lg font-medium text-slate-800">No recent activity</h3>
            <p className="text-slate-500 max-w-sm mx-auto mt-2">
              You've successfully logged into the secure multi-tenant environment.
            </p>
          </div>
        </div>
      </main>
    </div>
  );
}
