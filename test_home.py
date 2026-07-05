import unittest
from unittest.mock import patch, MagicMock
import tkinter as tk
import os
import sys

# Ensure the project directory is in the path so we can import HOME
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from HOME import HomeScreen

class TestHomeScreen(unittest.TestCase):
    def setUp(self):
        """Set up the Tkinter environment for testing."""
        self.root = tk.Tk()
        self.root.withdraw()  # Hide the window during tests
        self.app = HomeScreen(self.root)

    def tearDown(self):
        """Clean up the Tkinter environment."""
        self.root.destroy()

    @patch('HOME.messagebox.showwarning')
    def test_handle_login_empty_fields(self, mock_warning):
        """Test that a warning is shown if credentials are empty."""
        self.app.username_entry.delete(0, tk.END)
        self.app.password_entry.delete(0, tk.END)
        
        self.app.handle_login()
        
        mock_warning.assert_called_with("Warning", "Please enter credentials.")

    @patch('HOME.login')
    @patch('HOME.messagebox.showerror')
    def test_handle_login_invalid_credentials(self, mock_error, mock_login):
        """Test behavior when the auth.login function returns False."""
        mock_login.return_value = False
        
        self.app.username_entry.insert(0, "wrong_user")
        self.app.password_entry.insert(0, "wrong_pass")
        
        self.app.handle_login()
        
        mock_login.assert_called_with("wrong_user", "wrong_pass")
        mock_error.assert_called_with("Error", "Invalid administrator credentials.")

    @patch('HOME.login')
    @patch('HOME.subprocess.Popen')
    @patch('HOME.messagebox.showinfo')
    def test_handle_login_success(self, mock_info, mock_popen, mock_login):
        """Test successful login: message shown and dashboard launched."""
        mock_login.return_value = True
        # Mock the process object returned by subprocess.Popen
        mock_process = MagicMock()
        mock_popen.return_value = mock_process
        
        self.app.username_entry.insert(0, "admin")
        self.app.password_entry.insert(0, "password")
        
        self.app.handle_login()
        
        mock_info.assert_called_with("Success", "Authenticated as Administrator")
        self.assertTrue(mock_popen.called)
        # Verify that the dashboard script path is correct in the call
        args, _ = mock_popen.call_args
        self.assertIn("DASHBOARD.PY.py", args[0][1])

    def test_check_process_failure(self):
        """Test check_process when the spawned dashboard fails."""
        mock_process = MagicMock()
        mock_process.poll.return_value = 0 # Process finished
        mock_process.returncode = 1        # Finished with error
        
        with patch('HOME.messagebox.showerror') as mock_error:
            with patch.object(self.root, 'deiconify') as mock_deiconify:
                self.app.check_process(mock_process)
                mock_error.assert_called_with("Error", "System dashboard failed to start.")
                mock_deiconify.assert_called_once()

if __name__ == "__main__":
    unittest.main()