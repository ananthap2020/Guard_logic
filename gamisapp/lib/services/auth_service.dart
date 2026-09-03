import 'package:flutter/material.dart';

class AuthService extends ChangeNotifier {
  static final AuthService _instance = AuthService._internal();
  factory AuthService() => _instance;
  AuthService._internal();

  bool _isLoggedIn = false;
  bool get isLoggedIn => _isLoggedIn;

  // Fake login method (for now)
  bool login(String email, String password) {
    // simple validation
    if (email.isNotEmpty && password.isNotEmpty) {
      _isLoggedIn = true;
      // Use microtask to ensure listeners are notified after the current call stack
      Future.microtask(() => notifyListeners());
      return true;
    }
    return false;
  }

  // Fake logout method
  void logout() {
    _isLoggedIn = false;
    Future.microtask(() => notifyListeners());
  }
}
