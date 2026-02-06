import 'package:flutter/material.dart';

void main() {
  runApp(const MasjidApp());
}

class MasjidApp extends StatelessWidget {
  const MasjidApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Masjid Box',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF0F766E)),
        useMaterial3: true,
      ),
      home: const HomeScreen(),
    );
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int currentIndex = 0;
  final pages = const [
    DashboardScreen(),
    DiscoverScreen(),
    DonationsScreen(),
    ProfileScreen(),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Masjid Box')),
      body: pages[currentIndex],
      bottomNavigationBar: NavigationBar(
        selectedIndex: currentIndex,
        onDestinationSelected: (index) => setState(() => currentIndex = index),
        destinations: const [
          NavigationDestination(icon: Icon(Icons.home), label: 'Home'),
          NavigationDestination(icon: Icon(Icons.map), label: 'Discover'),
          NavigationDestination(icon: Icon(Icons.volunteer_activism), label: 'Donate'),
          NavigationDestination(icon: Icon(Icons.person), label: 'Profile'),
        ],
      ),
    );
  }
}

class DashboardScreen extends StatelessWidget {
  const DashboardScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: const [
        Text('Next Prayer: Dhuhr in 1h 12m', style: TextStyle(fontSize: 18)),
        SizedBox(height: 16),
        PrayerCard(title: 'Fajr', time: '05:10', iqamah: '05:30'),
        PrayerCard(title: 'Dhuhr', time: '12:30', iqamah: '13:00'),
        PrayerCard(title: 'Asr', time: '15:45', iqamah: '16:15'),
      ],
    );
  }
}

class DiscoverScreen extends StatelessWidget {
  const DiscoverScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: const [
        Text('Nearby Mosques', style: TextStyle(fontSize: 18)),
        SizedBox(height: 12),
        ListTile(title: Text('Masjid Noor'), subtitle: Text('2.1 km • Riyadh')),
        ListTile(title: Text('Masjid Al-Falah'), subtitle: Text('3.4 km • Riyadh')),
      ],
    );
  }
}

class DonationsScreen extends StatelessWidget {
  const DonationsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: [
        const Text('Donate', style: TextStyle(fontSize: 18)),
        const SizedBox(height: 12),
        Card(
          child: ListTile(
            title: const Text('Ramadan Food Baskets'),
            subtitle: const Text('Goal: SAR 50,000'),
            trailing: ElevatedButton(onPressed: () {}, child: const Text('Give')),
          ),
        ),
      ],
    );
  }
}

class ProfileScreen extends StatelessWidget {
  const ProfileScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return ListView(
      padding: const EdgeInsets.all(16),
      children: const [
        ListTile(title: Text('Your Profile'), subtitle: Text('Notifications, receipts, and settings')),
        ListTile(title: Text('Donation History')),
      ],
    );
  }
}

class PrayerCard extends StatelessWidget {
  final String title;
  final String time;
  final String iqamah;

  const PrayerCard({super.key, required this.title, required this.time, required this.iqamah});

  @override
  Widget build(BuildContext context) {
    return Card(
      child: ListTile(
        title: Text(title),
        subtitle: Text('Athan: $time • Iqamah: $iqamah'),
      ),
    );
  }
}
