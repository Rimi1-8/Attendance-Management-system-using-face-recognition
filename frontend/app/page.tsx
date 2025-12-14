"use client";

import Link from "next/link";
import { Camera, Users, FileSpreadsheet, UserPlus, Upload, CheckCircle } from "lucide-react";
import { useEffect, useState } from "react";

export default function HomePage() {
  const [totalStudents, setTotalStudents] = useState(0);

  useEffect(() => {
    // Fetch total students count
    fetch("http://localhost:5000/api/students/count")
      .then((res) => res.json())
      .then((data) => {
        if (data.success) {
          setTotalStudents(data.count);
        }
      })
      .catch((err) => console.error("Error fetching student count:", err));
  }, []);

  return (
    <main className="min-h-screen bg-gray-50">
      {/* Bootstrap-style Navigation Bar */}
      <nav className="bg-blue-600 text-white shadow-lg">
        <div className="container mx-auto px-4">
          <div className="flex justify-between items-center py-4">
            <Link href="/" className="flex items-center gap-2 text-xl font-bold hover:opacity-90 transition">
              <CheckCircle className="w-6 h-6" />
              Face Recognition Attendance
            </Link>
            
            <div className="flex gap-6">
              <Link href="/" className="hover:opacity-80 transition font-medium">
                Home
              </Link>
              <Link href="/signin" className="hover:opacity-80 transition font-medium">
                Sign In
              </Link>
              <Link href="/signup" className="hover:opacity-80 transition font-medium">
                Sign Up
              </Link>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      <div className="container mx-auto px-4 py-12">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-gray-800 mb-4 flex items-center justify-center gap-3">
            <Camera className="w-12 h-12 text-blue-600" />
            Face Recognition Attendance System
          </h1>
          <p className="text-xl text-gray-600">
            Automated attendance tracking using AI-powered facial recognition technology
          </p>
        </div>

        {/* Feature Cards */}
        <div className="grid md:grid-cols-3 gap-6 mb-12">
          {/* Total Students Card */}
          <div className="bg-white rounded-lg shadow-lg p-8 text-center hover:shadow-xl transition">
            <div className="flex justify-center mb-4">
              <Users className="w-16 h-16 text-blue-600" />
            </div>
            <h5 className="text-xl font-semibold mb-2">Total Students</h5>
            <p className="text-5xl font-bold text-gray-800 mb-4">{totalStudents}</p>
            <Link
              href="/signup"
              className="inline-flex items-center gap-2 px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition font-medium"
            >
              <UserPlus className="w-5 h-5" />
              Manage Students
            </Link>
          </div>

          {/* Mark Attendance Card */}
          <div className="bg-white rounded-lg shadow-lg p-8 text-center hover:shadow-xl transition">
            <div className="flex justify-center mb-4">
              <Camera className="w-16 h-16 text-green-600" />
            </div>
            <h5 className="text-xl font-semibold mb-2">Mark Attendance</h5>
            <p className="text-gray-600 mb-6">Upload a class photo to automatically mark attendance</p>
            <Link
              href="/signin"
              className="inline-flex items-center gap-2 px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition font-medium"
            >
              <Upload className="w-5 h-5" />
              Upload Photo
            </Link>
          </div>

          {/* Excel Reports Card */}
          <div className="bg-white rounded-lg shadow-lg p-8 text-center hover:shadow-xl transition">
            <div className="flex justify-center mb-4">
              <FileSpreadsheet className="w-16 h-16 text-cyan-600" />
            </div>
            <h5 className="text-xl font-semibold mb-2">Excel Reports</h5>
            <p className="text-gray-600 mb-6">Attendance reports are generated in Excel format</p>
            <button
              disabled
              className="inline-flex items-center gap-2 px-6 py-3 bg-gray-300 text-gray-600 rounded-lg cursor-not-allowed font-medium"
            >
              <FileSpreadsheet className="w-5 h-5" />
              View Reports
            </button>
          </div>
        </div>

        {/* How It Works Section */}
        <div className="bg-white rounded-lg shadow-lg mb-12">
          <div className="bg-blue-600 text-white px-6 py-4 rounded-t-lg">
            <h5 className="text-xl font-semibold flex items-center gap-2">
              <CheckCircle className="w-6 h-6" />
              How It Works
            </h5>
          </div>
          <div className="p-8">
            <div className="grid md:grid-cols-4 gap-6 text-center">
              <div>
                <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mx-auto mb-3">
                  1
                </div>
                <h6 className="font-semibold mb-2">Add Students</h6>
                <p className="text-sm text-gray-600">Register students with their photos</p>
              </div>
              <div>
                <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mx-auto mb-3">
                  2
                </div>
                <h6 className="font-semibold mb-2">Upload Photo</h6>
                <p className="text-sm text-gray-600">Upload a class photo</p>
              </div>
              <div>
                <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mx-auto mb-3">
                  3
                </div>
                <h6 className="font-semibold mb-2">AI Detection</h6>
                <p className="text-sm text-gray-600">System recognizes faces automatically</p>
              </div>
              <div>
                <div className="w-16 h-16 bg-blue-600 text-white rounded-full flex items-center justify-center text-2xl font-bold mx-auto mb-3">
                  4
                </div>
                <h6 className="font-semibold mb-2">Get Report</h6>
                <p className="text-sm text-gray-600">Download Excel attendance report</p>
              </div>
            </div>
          </div>
        </div>

        {/* Features Section */}
        <div className="bg-white rounded-lg shadow-lg">
          <div className="bg-gray-700 text-white px-6 py-4 rounded-t-lg">
            <h5 className="text-xl font-semibold flex items-center gap-2">
              <CheckCircle className="w-6 h-6" />
              Features
            </h5>
          </div>
          <div className="p-8">
            <div className="grid md:grid-cols-2 gap-8">
              <ul className="space-y-3">
                <li className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-green-600 flex-shrink-0" />
                  <span>AI-powered face recognition</span>
                </li>
                <li className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-green-600 flex-shrink-0" />
                  <span>Automatic attendance marking</span>
                </li>
                <li className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-green-600 flex-shrink-0" />
                  <span>Excel report generation</span>
                </li>
              </ul>
              <ul className="space-y-3">
                <li className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-green-600 flex-shrink-0" />
                  <span>Easy student management</span>
                </li>
                <li className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-green-600 flex-shrink-0" />
                  <span>Fast and accurate detection</span>
                </li>
                <li className="flex items-center gap-3">
                  <CheckCircle className="w-5 h-5 text-green-600 flex-shrink-0" />
                  <span>User-friendly interface</span>
                </li>
              </ul>
            </div>
          </div>
        </div>
      </div>

      {/* Footer */}
      <footer className="bg-gray-800 text-white text-center py-6 mt-12">
        <div className="container mx-auto px-4">
          <p className="mb-0">© 2025 Face Recognition Attendance System | Powered by Python, Flask & DeepFace</p>
        </div>
      </footer>
    </main>
  );
}
