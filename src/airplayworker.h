#pragma once

#include <QProcess>

class AirPlayWorker : public QProcess {
    Q_OBJECT
public:
    explicit AirPlayWorker(QObject *parent);
    void startAirplay(const QStringList &args);
    void stopAirplay();
    static int runEngine();

signals:
    void engineReady();
};
