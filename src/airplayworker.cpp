#include "airplayworker.h"
#include "uxplay_api.h"

#include <QCoreApplication>
#include <QFileInfo>
#include <QJsonArray>
#include <QJsonDocument>
#include <glib.h>
#include <windows.h>
#include <iostream>
#include <vector>

void AirPlayWorker::startAirplay(const QStringList &args) {
    // Keep passwords and other private arguments off the Windows command line.
    setProcessChannelMode(QProcess::ForwardedChannels);
    start(QCoreApplication::applicationFilePath(), {"--uxplay-engine"});
    write(QJsonDocument(QJsonArray::fromStringList(args)).toJson(QJsonDocument::Compact) + '\n');
}

void AirPlayWorker::stopAirplay() {
    closeWriteChannel();
    if (state() != NotRunning && !waitForFinished(3000)) {
        kill();
        waitForFinished();
    }
}

int AirPlayWorker::runEngine() {
    std::string line;
    if (!std::getline(std::cin, line)) return 1;
    const auto input = QJsonDocument::fromJson(QByteArray::fromStdString(line));
    if (!input.isArray()) return 1;

    // The BLE beacon checks argv[0] against the process owning the advertised PID.
    QList<QByteArray> args{QFileInfo(QCoreApplication::applicationFilePath()).fileName().toUtf8()};
    for (const auto &arg : input.array()) {
        if (!arg.isString()) return 1;
        if (!arg.toString().trimmed().isEmpty()) args.append(arg.toString().toUtf8());
    }
    std::vector<char *> argv;
    argv.reserve(args.size() + 1);
    for (auto &arg : args) argv.push_back(arg.data());
    argv.push_back(nullptr);

    // A closed pipe means Quit, Restart, or loss of the parent. Stop on UxPlay's GLib thread.
    g_timeout_add(100, [](gpointer) -> gboolean {
        if (PeekNamedPipe(GetStdHandle(STD_INPUT_HANDLE), nullptr, 0, nullptr, nullptr, nullptr))
            return G_SOURCE_CONTINUE;
        stop_uxplay();
        return G_SOURCE_REMOVE;
    }, nullptr);
    return start_uxplay(static_cast<int>(args.size()), argv.data());
}
