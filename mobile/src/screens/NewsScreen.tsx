import React, { useEffect, useState } from 'react';
import { View, Text, StyleSheet, FlatList } from 'react-native';
import axios from 'axios';
import { colors } from '../theme/colors';

const API_BASE = process.env.EXPO_PUBLIC_API_BASE || 'http://localhost:8000';

type Item = { time: string; currency?: string; title: string; impact?: string };

export default function NewsScreen() {
  const [items, setItems] = useState<Item[]>([]);

  useEffect(() => {
    const load = async () => {
      try {
        const res = await axios.get(`${API_BASE}/news/calendar`);
        setItems(res.data);
      } catch {}
    };
    load();
  }, []);

  return (
    <View style={styles.container}>
      <Text style={styles.title}>Economic Calendar</Text>
      <FlatList
        data={items}
        keyExtractor={(item, idx) => `${idx}`}
        renderItem={({ item }) => (
          <View style={styles.card}>
            <Text style={styles.cardTitle}>{item.title}</Text>
            <Text style={styles.cardText}>{item.time} {item.currency ? `· ${item.currency}` : ''} {item.impact ? `· ${item.impact}` : ''}</Text>
          </View>
        )}
      />
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: colors.background, padding: 16 },
  title: { color: colors.gold, fontSize: 20, marginBottom: 12 },
  card: { backgroundColor: colors.surface, padding: 12, borderRadius: 8, marginBottom: 10 },
  cardTitle: { color: colors.text, fontWeight: '600' },
  cardText: { color: colors.muted },
});
