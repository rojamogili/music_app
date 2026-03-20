import 'dart:io';
import 'package:path_provider/path_provider.dart';

class MusicDownloader {
  static Future<void> downloadSongs(List<String> songs, {
    String? outputDir,
  }) async {
    outputDir = '/Users/rojamogili/my-work/apps/music_app';
    // outputDir = '/storage/emulated/0/Download';
    // Use the provided directory or default to app's temp directory
    // outputDir ??= '${(await getTemporaryDirectory()).path}/music';
    print('[MusicDownloader] Starting download process...');
    print('[MusicDownloader] Output directory: $outputDir');
    print('[MusicDownloader] Songs to download: ${songs.length}');
    
    final outputDirFile = Directory(outputDir);
    
    // Create directory if it doesn't exist
    try {
      if (!await outputDirFile.exists()) {
        print('[MusicDownloader] Directory does not exist, creating...');
        await outputDirFile.create(recursive: true);
        print('[MusicDownloader] ✓ Created directory: $outputDir');
      } else {
        print('[MusicDownloader] Directory already exists: $outputDir');
      }
    } catch (e) {
      print('[MusicDownloader] ✗ Error creating directory: $e');
      rethrow;
    }
    print('version check starting');
    try {
      final versionResult = await Process.run('yt-dlp', ['--version']);
      print('[MusicDownloader] yt-dlp version: ${versionResult.stdout}');
    } catch (e) {
      print('[MusicDownloader] ✗ yt-dlp check failed: $e');
      rethrow;
    }

    // Download MP3s using yt-dlp
    for (int i = 0; i < songs.length; i++) {
      final song = songs[i];
      print('------song------- $song');
      print('[MusicDownloader] [${i + 1}/${songs.length}] Starting download: $song');
      
      try {
        final result = await Process.run('yt-dlp', [
          '--format', 'bestaudio/best',
          '--output', '$outputDir/%(title)s.%(ext)s',
          '--extract-audio',
          '--audio-format', 'mp3',
          '--audio-quality', '192K',
          '--no-playlist',
          '--user-agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
          '--socket-timeout', '30',
          '--retries', '3',
          '-x',  // Short form for --extract-audio
          'ytsearch1:$song',
        ]);
        
        print('[MusicDownloader] Exit code: ${result.exitCode}');
        
        if (result.exitCode == 0) {
          print('[MusicDownloader] ✓ Successfully downloaded: $song');
          print('[MusicDownloader] Songs stored in: $outputDir');
        } else {
          print('[MusicDownloader] ✗ Error downloading $song');
          print('[MusicDownloader] Error output: ${result.stderr}');
          print('[MusicDownloader] Standard output: ${result.stdout}');
        }
      } catch (e) {
        print('[MusicDownloader] ✗ Exception during download of $song: $e');
      }
    }

    // print('[MusicDownloader] Download process completed');
  }
}
