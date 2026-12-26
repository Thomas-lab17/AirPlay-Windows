#pragma once

#include <QProcess>

class AirPlayWorker : public QProcess {
public:
    using QProcess::QProcess;
    void startAirplay(const QStringList &args);
    void stopAirplay();
    static int runEngine();
};
