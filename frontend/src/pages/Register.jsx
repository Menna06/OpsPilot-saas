import { useState } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { Building, User, Mail, Lock, ArrowRight, Loader2 } from 'lucide-react';
import apiClient from '../api/client';
import background from '../assets/background.png';
import cardBg from '../assets/card_bg.png';

export default function Register() {
  const [formData, setFormData] = useState({
    company_name: '',
    email: '',
    full_name: '',
    password: ''
  });
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  
  const navigate = useNavigate();

  const passwordRegex = /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[\W_]).{8,}$/;

  const handleRegister = async (e) => {
    e.preventDefault();
    setError(null);

    if (!passwordRegex.test(formData.password)) {
      setError('Password must be 8+ chars with a capital, lowercase, number & symbol.');
      return;
    }

    setLoading(true);

    try {
      const payload = {
        company_name: formData.company_name,
        full_name: formData.full_name,
        email: formData.email,
        password: formData.password,
      };
      await apiClient.post('/auth/register', payload);
      navigate('/login');
    } catch (err) {
      setError(err.response?.data?.detail || 'Registration failed');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const inputClass = "block w-full pl-9 pr-3 py-2.5 rounded-xl text-sm text-white placeholder-white/25 focus:outline-none focus:ring-2 focus:ring-white/30 transition-all";
  const inputStyle = { background: 'rgba(255,255,255,0.08)', border: '1px solid rgba(255,255,255,0.12)' };
  const iconClass = "absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none";

  return (
    <div
      className="min-h-screen flex items-center justify-center relative overflow-hidden py-12"
      style={{ backgroundImage: `url(${background})`, backgroundSize: 'cover', backgroundPosition: 'center' }}
    >
      {/* Card: the provided image as background, form fields overlaid on top */}
      <div
        className="relative w-full max-w-md overflow-hidden"
        style={{
          backgroundImage: `url(${cardBg})`,
          backgroundSize: 'cover',
          backgroundPosition: 'center',
          borderRadius: '20px',
          boxShadow: '0 40px 100px rgba(0,0,0,0.4)',
        }}
      >
        {/* Subtle dark overlay for readability */}
        <div
          className="absolute inset-0"
          style={{ background: 'rgba(0,0,0,0.38)', borderRadius: '20px' }}
        />

        {/* Form content on top of the card image */}
        <div className="relative z-10 px-8 pt-10 pb-8">
          <div className="mb-6">
            <h2 className="text-2xl font-bold text-white tracking-tight">Create Account</h2>
            <p className="text-white/50 mt-1 text-sm">Register your company on OpsPilot</p>
          </div>

          {error && (
            <div
              className="text-red-300 p-3 rounded-xl text-sm mb-4 border border-red-400/20"
              style={{ background: 'rgba(239,68,68,0.12)' }}
            >
              {error}
            </div>
          )}

          <form onSubmit={handleRegister} className="space-y-3.5">
            <div>
              <label className="block text-xs font-semibold text-white/40 uppercase tracking-widest mb-1.5">Company Name</label>
              <div className="relative">
                <div className={iconClass}><Building size={15} className="text-white/30" /></div>
                <input type="text" name="company_name" required className={inputClass} style={inputStyle} placeholder="Acme Plumbing" value={formData.company_name} onChange={handleChange} />
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-white/40 uppercase tracking-widest mb-1.5">Admin Name</label>
              <div className="relative">
                <div className={iconClass}><User size={15} className="text-white/30" /></div>
                <input type="text" name="full_name" required className={inputClass} style={inputStyle} placeholder="Jane Doe" value={formData.full_name} onChange={handleChange} />
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-white/40 uppercase tracking-widest mb-1.5">Email Address</label>
              <div className="relative">
                <div className={iconClass}><Mail size={15} className="text-white/30" /></div>
                <input type="email" name="email" required className={inputClass} style={inputStyle} placeholder="jane@acme.com" value={formData.email} onChange={handleChange} />
              </div>
            </div>

            <div>
              <label className="block text-xs font-semibold text-white/40 uppercase tracking-widest mb-1.5">Password</label>
              <div className="relative">
                <div className={iconClass}><Lock size={15} className="text-white/30" /></div>
                <input type="password" name="password" required className={inputClass} style={inputStyle} placeholder="••••••••" value={formData.password} onChange={handleChange} />
              </div>
              <p className="text-xs text-white/25 mt-1.5">Requires capital, lowercase, number & symbol.</p>
            </div>

            <button
              type="submit"
              disabled={loading}
              className="w-full flex items-center justify-center py-2.5 px-4 rounded-xl text-sm font-semibold text-white transition-all duration-200 disabled:opacity-60 group mt-1"
              style={{ background: 'rgba(255,255,255,0.15)', border: '1px solid rgba(255,255,255,0.2)', backdropFilter: 'blur(8px)' }}
            >
              {loading ? (
                <Loader2 className="animate-spin h-5 w-5" />
              ) : (
                <>
                  Create Account
                  <ArrowRight size={15} className="ml-2 group-hover:translate-x-1 transition-transform" />
                </>
              )}
            </button>
          </form>

          <div className="mt-5 text-center text-xs text-white/35">
            Already have an account?{' '}
            <Link to="/login" className="font-semibold text-white/70 hover:text-white transition-colors">
              Sign in
            </Link>
          </div>


        </div>
      </div>
    </div>
  );
}
